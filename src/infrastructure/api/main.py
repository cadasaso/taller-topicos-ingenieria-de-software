from __future__ import annotations

from contextlib import asynccontextmanager
from datetime import datetime
from typing import Any

from fastapi import Depends, FastAPI, HTTPException, Query, status
from fastapi.middleware.cors import CORSMiddleware
from sqlalchemy.orm import Session

from src.application.chat_service import ChatService
from src.application.dtos import (
    ChatHistoryDTO,
    ChatMessageRequestDTO,
    ChatMessageResponseDTO,
    ProductDTO,
)
from src.application.product_service import ProductService
from src.domain.exceptions import ChatServiceError, ProductNotFoundError
from src.infrastructure.db.database import get_db, init_db
from src.infrastructure.llm_providers.gemini_service import GeminiService
from src.infrastructure.repositories.chat_repository import SQLChatRepository
from src.infrastructure.repositories.product_repository import SQLProductRepository


@asynccontextmanager
async def lifespan(app: FastAPI):
    """
    Gestiona el ciclo de vida de la aplicación.

    Al iniciar la API, crea las tablas necesarias y carga los datos
    iniciales si la base de datos está vacía.
    """
    init_db()
    yield


app = FastAPI(
    title="E-commerce Chat AI API",
    description=(
        "API REST para e-commerce de zapatos con chat inteligente "
        "basado en Google Gemini."
    ),
    version="1.0.0",
    lifespan=lifespan,
)

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)


@app.get("/")
def read_root() -> dict[str, Any]:
    """
    Retorna información básica de la API.

    Returns:
        dict[str, Any]: Mensaje de bienvenida y endpoints principales.
    """
    return {
        "message": "Bienvenido a la API de E-commerce Chat AI",
        "version": "1.0.0",
        "docs": "/docs",
        "health": "/health",
        "endpoints": {
            "products": "/products",
            "product_by_id": "/products/{product_id}",
            "chat": "/chat",
            "chat_history": "/chat/history/{session_id}",
        },
    }


@app.get("/products", response_model=list[ProductDTO])
def get_products(db: Session = Depends(get_db)) -> list[ProductDTO]:
    """
    Obtiene la lista completa de productos.

    Args:
        db (Session): Sesión de base de datos inyectada.

    Returns:
        list[ProductDTO]: Lista de productos registrados.
    """
    product_repository = SQLProductRepository(db)
    product_service = ProductService(product_repository)
    return product_service.get_all_products()


@app.get("/products/{product_id}", response_model=ProductDTO)
def get_product_by_id(
    product_id: int,
    db: Session = Depends(get_db),
) -> ProductDTO:
    """
    Obtiene un producto por su identificador.

    Args:
        product_id (int): Identificador del producto.
        db (Session): Sesión de base de datos inyectada.

    Returns:
        ProductDTO: Producto encontrado.

    Raises:
        HTTPException: Si el producto no existe.
    """
    product_repository = SQLProductRepository(db)
    product_service = ProductService(product_repository)

    try:
        return product_service.get_product_by_id(product_id)
    except ProductNotFoundError as error:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail=str(error),
        ) from error


@app.post("/chat", response_model=ChatMessageResponseDTO)
async def chat(
    request: ChatMessageRequestDTO,
    db: Session = Depends(get_db),
) -> ChatMessageResponseDTO:
    """
    Procesa un mensaje del usuario y genera una respuesta con IA.

    Args:
        request (ChatMessageRequestDTO): Mensaje enviado por el usuario.
        db (Session): Sesión de base de datos inyectada.

    Returns:
        ChatMessageResponseDTO: Respuesta generada por el asistente.

    Raises:
        HTTPException: Si ocurre un error durante el procesamiento.
    """
    try:
        product_repository = SQLProductRepository(db)
        chat_repository = SQLChatRepository(db)
        ai_service = GeminiService()

        chat_service = ChatService(
            product_repository=product_repository,
            chat_repository=chat_repository,
            ai_service=ai_service,
        )

        return await chat_service.process_message(request)
    except ChatServiceError as error:
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail=str(error),
        ) from error
    except Exception as error:
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail=f"Error interno del servidor: {error}",
        ) from error


@app.get("/chat/history/{session_id}", response_model=list[ChatHistoryDTO])
def get_chat_history(
    session_id: str,
    limit: int = Query(default=10, ge=1, le=100),
    db: Session = Depends(get_db),
) -> list[ChatHistoryDTO]:
    """
    Obtiene el historial de una sesión de chat.

    Args:
        session_id (str): Identificador de la sesión.
        limit (int): Cantidad máxima de mensajes a retornar.
        db (Session): Sesión de base de datos inyectada.

    Returns:
        list[ChatHistoryDTO]: Historial de la sesión.
    """
    product_repository = SQLProductRepository(db)
    chat_repository = SQLChatRepository(db)
    ai_service = GeminiService()

    chat_service = ChatService(
        product_repository=product_repository,
        chat_repository=chat_repository,
        ai_service=ai_service,
    )

    return chat_service.get_session_history(session_id=session_id, limit=limit)


@app.delete("/chat/history/{session_id}")
def delete_chat_history(
    session_id: str,
    db: Session = Depends(get_db),
) -> dict[str, Any]:
    """
    Elimina el historial completo de una sesión.

    Args:
        session_id (str): Identificador de la sesión.
        db (Session): Sesión de base de datos inyectada.

    Returns:
        dict[str, Any]: Resultado de la operación.
    """
    product_repository = SQLProductRepository(db)
    chat_repository = SQLChatRepository(db)
    ai_service = GeminiService()

    chat_service = ChatService(
        product_repository=product_repository,
        chat_repository=chat_repository,
        ai_service=ai_service,
    )

    deleted_messages = chat_service.clear_session_history(session_id)

    return {
        "session_id": session_id,
        "deleted_messages": deleted_messages,
        "message": "Historial eliminado correctamente.",
    }


@app.get("/health")
def health_check() -> dict[str, str]:
    """
    Retorna el estado de salud de la aplicación.

    Returns:
        dict[str, str]: Estado actual y marca de tiempo.
    """
    return {
        "status": "ok",
        "timestamp": datetime.utcnow().isoformat(),
    }
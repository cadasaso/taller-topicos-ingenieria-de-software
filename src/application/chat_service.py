from __future__ import annotations

from datetime import datetime

from src.application.dtos import (
    ChatHistoryDTO,
    ChatMessageRequestDTO,
    ChatMessageResponseDTO,
)
from src.domain.entities import ChatContext, ChatMessage
from src.domain.exceptions import ChatServiceError
from src.domain.repositories import IChatRepository, IProductRepository


class ChatService:
    """
    Servicio de aplicación para gestionar el chat con IA.

    Este servicio coordina el acceso a productos, historial conversacional
    y proveedor de IA para generar respuestas contextualizadas.
    """

    def __init__(
        self,
        product_repository: IProductRepository,
        chat_repository: IChatRepository,
        ai_service,
    ) -> None:
        """
        Inicializa el servicio con sus dependencias.

        Args:
            product_repository (IProductRepository): Repositorio de productos.
            chat_repository (IChatRepository): Repositorio de historial de chat.
            ai_service: Servicio de IA encargado de generar respuestas.
        """
        self.product_repository = product_repository
        self.chat_repository = chat_repository
        self.ai_service = ai_service

    async def process_message(
        self,
        request: ChatMessageRequestDTO,
    ) -> ChatMessageResponseDTO:
        """
        Procesa un mensaje del usuario y genera una respuesta con IA.

        Flujo:
            1. Obtiene todos los productos.
            2. Recupera mensajes recientes.
            3. Construye el contexto conversacional.
            4. Solicita una respuesta al servicio de IA.
            5. Guarda el mensaje del usuario.
            6. Guarda la respuesta del asistente.
            7. Retorna un DTO de respuesta.

        Args:
            request (ChatMessageRequestDTO): Mensaje enviado por el usuario.

        Returns:
            ChatMessageResponseDTO: Respuesta final del asistente.

        Raises:
            ChatServiceError: Si ocurre un error durante el procesamiento.
        """
        try:
            products = self.product_repository.get_all()
            recent_messages = self.chat_repository.get_recent_messages(
                request.session_id,
                6,
            )
            context = ChatContext(messages=recent_messages)

            assistant_response = await self.ai_service.generate_response(
                user_message=request.message,
                products=products,
                context=context,
            )

            current_timestamp = datetime.utcnow()

            user_message = ChatMessage(
                id=None,
                session_id=request.session_id,
                role="user",
                message=request.message,
                timestamp=current_timestamp,
            )

            assistant_message = ChatMessage(
                id=None,
                session_id=request.session_id,
                role="assistant",
                message=assistant_response,
                timestamp=datetime.utcnow(),
            )

            self.chat_repository.save_message(user_message)
            self.chat_repository.save_message(assistant_message)

            return ChatMessageResponseDTO(
                session_id=request.session_id,
                user_message=request.message,
                assistant_message=assistant_response,
                timestamp=assistant_message.timestamp,
            )
        except Exception as error:
            raise ChatServiceError(
                f"Error al procesar el mensaje del chat: {error}",
            ) from error

    def get_session_history(
        self,
        session_id: str,
        limit: int | None = None,
    ) -> list[ChatHistoryDTO]:
        """
        Obtiene el historial de una sesión de chat.

        Args:
            session_id (str): Identificador de la sesión.
            limit (int | None): Cantidad máxima de mensajes a retornar.

        Returns:
            list[ChatHistoryDTO]: Historial formateado para respuesta.
        """
        messages = self.chat_repository.get_session_history(session_id, limit)
        return [ChatHistoryDTO.model_validate(message) for message in messages]

    def clear_session_history(self, session_id: str) -> int:
        """
        Elimina el historial completo de una sesión.

        Args:
            session_id (str): Identificador de la sesión.

        Returns:
            int: Cantidad de mensajes eliminados.
        """
        return self.chat_repository.delete_session_history(session_id)
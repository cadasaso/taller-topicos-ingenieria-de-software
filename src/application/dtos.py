from __future__ import annotations

from datetime import datetime
from typing import Optional

from pydantic import BaseModel, ConfigDict, field_validator


class ProductDTO(BaseModel):
    """
    DTO para transferir datos de productos.

    Este modelo valida la información de entrada y salida relacionada
    con productos del e-commerce.

    Attributes:
        id (Optional[int]): Identificador del producto.
        name (str): Nombre del producto.
        brand (str): Marca del producto.
        category (str): Categoría del producto.
        size (str): Talla del producto.
        color (str): Color del producto.
        price (float): Precio del producto.
        stock (int): Cantidad disponible en inventario.
        description (str): Descripción del producto.
    """

    model_config = ConfigDict(from_attributes=True)

    id: Optional[int] = None
    name: str
    brand: str
    category: str
    size: str
    color: str
    price: float
    stock: int
    description: str

    @field_validator("name")
    @classmethod
    def name_not_empty(cls, value: str) -> str:
        """
        Valida que el nombre del producto no esté vacío.

        Args:
            value (str): Valor del nombre.

        Returns:
            str: Nombre validado.

        Raises:
            ValueError: Si el nombre está vacío.
        """
        if not value or not value.strip():
            raise ValueError("El nombre del producto no puede estar vacío.")
        return value

    @field_validator("price")
    @classmethod
    def price_must_be_positive(cls, value: float) -> float:
        """
        Valida que el precio sea mayor a 0.

        Args:
            value (float): Precio del producto.

        Returns:
            float: Precio validado.

        Raises:
            ValueError: Si el precio no es mayor a 0.
        """
        if value <= 0:
            raise ValueError("El precio debe ser mayor a 0.")
        return value

    @field_validator("stock")
    @classmethod
    def stock_must_be_non_negative(cls, value: int) -> int:
        """
        Valida que el stock no sea negativo.

        Args:
            value (int): Stock del producto.

        Returns:
            int: Stock validado.

        Raises:
            ValueError: Si el stock es negativo.
        """
        if value < 0:
            raise ValueError("El stock no puede ser negativo.")
        return value


class ChatMessageRequestDTO(BaseModel):
    """
    DTO para recibir mensajes del usuario en el chat.

    Attributes:
        session_id (str): Identificador de la sesión conversacional.
        message (str): Mensaje enviado por el usuario.
    """

    session_id: str
    message: str

    @field_validator("message")
    @classmethod
    def message_not_empty(cls, value: str) -> str:
        """
        Valida que el mensaje no esté vacío.

        Args:
            value (str): Texto del mensaje.

        Returns:
            str: Mensaje validado.

        Raises:
            ValueError: Si el mensaje está vacío.
        """
        if not value or not value.strip():
            raise ValueError("El mensaje no puede estar vacío.")
        return value

    @field_validator("session_id")
    @classmethod
    def session_id_not_empty(cls, value: str) -> str:
        """
        Valida que el session_id no esté vacío.

        Args:
            value (str): Identificador de sesión.

        Returns:
            str: session_id validado.

        Raises:
            ValueError: Si el session_id está vacío.
        """
        if not value or not value.strip():
            raise ValueError("El session_id no puede estar vacío.")
        return value


class ChatMessageResponseDTO(BaseModel):
    """
    DTO para enviar la respuesta del chat al cliente.

    Attributes:
        session_id (str): Identificador de la sesión.
        user_message (str): Mensaje original del usuario.
        assistant_message (str): Respuesta generada por el asistente.
        timestamp (datetime): Fecha y hora de la respuesta.
    """

    session_id: str
    user_message: str
    assistant_message: str
    timestamp: datetime


class ChatHistoryDTO(BaseModel):
    """
    DTO para exponer el historial de mensajes de una sesión.

    Attributes:
        id (int): Identificador del mensaje.
        role (str): Rol del emisor del mensaje.
        message (str): Contenido del mensaje.
        timestamp (datetime): Fecha y hora del mensaje.
    """

    model_config = ConfigDict(from_attributes=True)

    id: int
    role: str
    message: str
    timestamp: datetime
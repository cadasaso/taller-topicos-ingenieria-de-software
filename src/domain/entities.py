from __future__ import annotations

from dataclasses import dataclass
from datetime import datetime
from typing import Optional


@dataclass
class Product:
    """
    Entidad que representa un producto en el e-commerce.

    Esta clase encapsula la lógica de negocio relacionada con productos,
    incluyendo validaciones de precio, stock y disponibilidad.

    Attributes:
        id (Optional[int]): Identificador único del producto.
        name (str): Nombre del producto.
        brand (str): Marca del producto.
        category (str): Categoría del producto.
        size (str): Talla del producto.
        color (str): Color del producto.
        price (float): Precio del producto. Debe ser mayor a 0.
        stock (int): Cantidad disponible en inventario. No puede ser negativo.
        description (str): Descripción del producto.
    """

    id: Optional[int]
    name: str
    brand: str
    category: str
    size: str
    color: str
    price: float
    stock: int
    description: str

    def __post_init__(self) -> None:
        """
        Ejecuta validaciones de negocio después de crear la entidad.

        Raises:
            ValueError: Si el nombre está vacío, el precio no es válido
                o el stock es negativo.
        """
        if not self.name or not self.name.strip():
            raise ValueError("El nombre del producto no puede estar vacío.")

        if self.price <= 0:
            raise ValueError("El precio del producto debe ser mayor a 0.")

        if self.stock < 0:
            raise ValueError("El stock del producto no puede ser negativo.")

    def is_available(self) -> bool:
        """
        Indica si el producto tiene stock disponible.

        Returns:
            bool: True si el stock es mayor a 0, en caso contrario False.
        """
        return self.stock > 0

    def reduce_stock(self, quantity: int) -> None:
        """
        Reduce el stock del producto en la cantidad indicada.

        Args:
            quantity (int): Cantidad a descontar del stock.

        Raises:
            ValueError: Si la cantidad no es positiva o si no hay stock suficiente.
        """
        if quantity <= 0:
            raise ValueError("La cantidad a reducir debe ser mayor a 0.")

        if quantity > self.stock:
            raise ValueError("No hay suficiente stock disponible.")

        self.stock -= quantity

    def increase_stock(self, quantity: int) -> None:
        """
        Aumenta el stock del producto en la cantidad indicada.

        Args:
            quantity (int): Cantidad a agregar al stock.

        Raises:
            ValueError: Si la cantidad no es positiva.
        """
        if quantity <= 0:
            raise ValueError("La cantidad a aumentar debe ser mayor a 0.")

        self.stock += quantity


@dataclass
class ChatMessage:
    """
    Entidad que representa un mensaje dentro de una conversación.

    Attributes:
        id (Optional[int]): Identificador único del mensaje.
        session_id (str): Identificador de la sesión de chat.
        role (str): Rol del emisor del mensaje. Puede ser 'user' o 'assistant'.
        message (str): Contenido del mensaje.
        timestamp (datetime): Fecha y hora de creación del mensaje.
    """

    id: Optional[int]
    session_id: str
    role: str
    message: str
    timestamp: datetime

    def __post_init__(self) -> None:
        """
        Ejecuta validaciones del mensaje de chat.

        Raises:
            ValueError: Si el role no es válido, el mensaje está vacío
                o la sesión no fue informada.
        """
        if self.role not in ("user", "assistant"):
            raise ValueError("El rol debe ser 'user' o 'assistant'.")

        if not self.message or not self.message.strip():
            raise ValueError("El mensaje no puede estar vacío.")

        if not self.session_id or not self.session_id.strip():
            raise ValueError("El session_id no puede estar vacío.")

    def is_from_user(self) -> bool:
        """
        Indica si el mensaje fue enviado por el usuario.

        Returns:
            bool: True si el rol es 'user'.
        """
        return self.role == "user"

    def is_from_assistant(self) -> bool:
        """
        Indica si el mensaje fue enviado por el asistente.

        Returns:
            bool: True si el rol es 'assistant'.
        """
        return self.role == "assistant"


@dataclass
class ChatContext:
    """
    Value Object que representa el contexto conversacional de una sesión.

    Esta clase conserva los mensajes recientes para que la IA tenga memoria
    de la conversación y responda con coherencia.

    Attributes:
        messages (list[ChatMessage]): Lista de mensajes de la conversación.
        max_messages (int): Número máximo de mensajes recientes a conservar.
    """

    messages: list[ChatMessage]
    max_messages: int = 6

    def get_recent_messages(self) -> list[ChatMessage]:
        """
        Obtiene los últimos mensajes del contexto según el límite configurado.

        Returns:
            list[ChatMessage]: Lista con los mensajes más recientes.
        """
        return self.messages[-self.max_messages:]

    def format_for_prompt(self) -> str:
        """
        Convierte los mensajes recientes en texto para incluirlos en el prompt.

        Returns:
            str: Historial formateado con etiquetas de Usuario y Asistente.
        """
        formatted_messages = []

        for message in self.get_recent_messages():
            speaker = "Usuario" if message.is_from_user() else "Asistente"
            formatted_messages.append(f"{speaker}: {message.message}")

        return "\n".join(formatted_messages)
from __future__ import annotations

from abc import ABC, abstractmethod
from typing import Optional

from .entities import Product, ChatMessage


class IProductRepository(ABC):
    """
    Interfaz que define el contrato para acceder a productos.

    Las implementaciones concretas de esta interfaz vivirán en la capa
    de infraestructura. Desde la capa de dominio solo definimos qué
    operaciones deben existir, no cómo se implementan.
    """

    @abstractmethod
    def get_all(self) -> list[Product]:
        """
        Obtiene todos los productos registrados.

        Returns:
            list[Product]: Lista completa de productos.
        """
        raise NotImplementedError

    @abstractmethod
    def get_by_id(self, product_id: int) -> Optional[Product]:
        """
        Busca un producto por su identificador.

        Args:
            product_id (int): Identificador del producto.

        Returns:
            Optional[Product]: El producto encontrado o None si no existe.
        """
        raise NotImplementedError

    @abstractmethod
    def get_by_brand(self, brand: str) -> list[Product]:
        """
        Obtiene los productos que pertenecen a una marca específica.

        Args:
            brand (str): Marca a consultar.

        Returns:
            list[Product]: Lista de productos de la marca indicada.
        """
        raise NotImplementedError

    @abstractmethod
    def get_by_category(self, category: str) -> list[Product]:
        """
        Obtiene los productos de una categoría específica.

        Args:
            category (str): Categoría a consultar.

        Returns:
            list[Product]: Lista de productos de la categoría indicada.
        """
        raise NotImplementedError

    @abstractmethod
    def save(self, product: Product) -> Product:
        """
        Guarda o actualiza un producto.

        Si el producto no tiene identificador, se debe crear.
        Si ya tiene identificador, se debe actualizar.

        Args:
            product (Product): Producto a persistir.

        Returns:
            Product: Producto guardado o actualizado.
        """
        raise NotImplementedError

    @abstractmethod
    def delete(self, product_id: int) -> bool:
        """
        Elimina un producto por su identificador.

        Args:
            product_id (int): Identificador del producto a eliminar.

        Returns:
            bool: True si se eliminó, False si no existía.
        """
        raise NotImplementedError


class IChatRepository(ABC):
    """
    Interfaz que define el contrato para gestionar mensajes de chat.

    Esta interfaz permite guardar mensajes, recuperar historial y
    obtener mensajes recientes para mantener el contexto conversacional.
    """

    @abstractmethod
    def save_message(self, message: ChatMessage) -> ChatMessage:
        """
        Guarda un mensaje de chat en el historial.

        Args:
            message (ChatMessage): Mensaje a guardar.

        Returns:
            ChatMessage: Mensaje guardado con su identificador asignado.
        """
        raise NotImplementedError

    @abstractmethod
    def get_session_history(
        self,
        session_id: str,
        limit: Optional[int] = None,
    ) -> list[ChatMessage]:
        """
        Obtiene el historial de una sesión de chat.

        Args:
            session_id (str): Identificador de la sesión.
            limit (Optional[int]): Cantidad máxima de mensajes a retornar.

        Returns:
            list[ChatMessage]: Historial de mensajes en orden cronológico.
        """
        raise NotImplementedError

    @abstractmethod
    def delete_session_history(self, session_id: str) -> int:
        """
        Elimina todo el historial de una sesión.

        Args:
            session_id (str): Identificador de la sesión.

        Returns:
            int: Cantidad de mensajes eliminados.
        """
        raise NotImplementedError

    @abstractmethod
    def get_recent_messages(self, session_id: str, count: int) -> list[ChatMessage]:
        """
        Obtiene los mensajes más recientes de una sesión.

        Args:
            session_id (str): Identificador de la sesión.
            count (int): Número de mensajes a recuperar.

        Returns:
            list[ChatMessage]: Mensajes recientes en orden cronológico.
        """
        raise NotImplementedError
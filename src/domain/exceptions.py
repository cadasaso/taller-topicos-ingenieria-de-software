"""
Excepciones específicas del dominio.

Estas excepciones representan errores de negocio y permiten expresar
problemas del sistema de forma clara y controlada.
"""


class ProductNotFoundError(Exception):
    """
    Excepción lanzada cuando no se encuentra un producto.

    Attributes:
        message (str): Mensaje descriptivo del error.
    """

    def __init__(self, product_id: int | None = None) -> None:
        """
        Inicializa la excepción con un mensaje personalizado.

        Args:
            product_id (int | None): Identificador del producto no encontrado.
        """
        if product_id is not None:
            self.message = f"Producto con ID {product_id} no encontrado."
        else:
            self.message = "Producto no encontrado."

        super().__init__(self.message)


class InvalidProductDataError(Exception):
    """
    Excepción lanzada cuando los datos de un producto son inválidos.

    Attributes:
        message (str): Mensaje descriptivo del error.
    """

    def __init__(self, message: str = "Datos de producto inválidos.") -> None:
        """
        Inicializa la excepción con un mensaje personalizado.

        Args:
            message (str): Descripción del error.
        """
        self.message = message
        super().__init__(self.message)


class ChatServiceError(Exception):
    """
    Excepción lanzada cuando ocurre un error en el servicio de chat.

    Attributes:
        message (str): Mensaje descriptivo del error.
    """

    def __init__(self, message: str = "Error en el servicio de chat.") -> None:
        """
        Inicializa la excepción con un mensaje personalizado.

        Args:
            message (str): Descripción del error.
        """
        self.message = message
        super().__init__(self.message)
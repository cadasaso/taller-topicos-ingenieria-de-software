from __future__ import annotations

from typing import Any

from src.application.dtos import ProductDTO
from src.domain.entities import Product
from src.domain.exceptions import ProductNotFoundError
from src.domain.repositories import IProductRepository


class ProductService:
    """
    Servicio de aplicación para gestionar operaciones de productos.

    Este servicio orquesta la lógica de negocio relacionada con productos,
    apoyándose en el repositorio inyectado para acceder a la persistencia.
    """

    def __init__(self, product_repository: IProductRepository) -> None:
        """
        Inicializa el servicio con su repositorio de productos.

        Args:
            product_repository (IProductRepository): Repositorio de productos.
        """
        self.product_repository = product_repository

    def get_all_products(self) -> list[ProductDTO]:
        """
        Obtiene todos los productos registrados.

        Returns:
            list[ProductDTO]: Lista completa de productos.
        """
        products = self.product_repository.get_all()
        return [ProductDTO.model_validate(product) for product in products]

    def get_product_by_id(self, product_id: int) -> ProductDTO:
        """
        Busca un producto por su identificador.

        Args:
            product_id (int): Identificador del producto.

        Returns:
            ProductDTO: Producto encontrado.

        Raises:
            ProductNotFoundError: Si el producto no existe.
        """
        product = self.product_repository.get_by_id(product_id)

        if product is None:
            raise ProductNotFoundError(product_id)

        return ProductDTO.model_validate(product)

    def search_products(self, filters: dict[str, Any]) -> list[ProductDTO]:
        """
        Busca productos aplicando filtros básicos.

        Soporta filtros por marca, categoría, color, talla y disponibilidad.

        Args:
            filters (dict[str, Any]): Diccionario con criterios de búsqueda.

        Returns:
            list[ProductDTO]: Productos que cumplen con los filtros.
        """
        brand = filters.get("brand")
        category = filters.get("category")
        color = filters.get("color")
        size = filters.get("size")
        available_only = filters.get("available_only", False)

        if brand:
            products = self.product_repository.get_by_brand(str(brand))
        elif category:
            products = self.product_repository.get_by_category(str(category))
        else:
            products = self.product_repository.get_all()

        filtered_products: list[Product] = []

        for product in products:
            if category and product.category.lower() != str(category).lower():
                continue

            if color and product.color.lower() != str(color).lower():
                continue

            if size and product.size.lower() != str(size).lower():
                continue

            if available_only and not product.is_available():
                continue

            filtered_products.append(product)

        return [ProductDTO.model_validate(product) for product in filtered_products]

    def create_product(self, product_dto: ProductDTO) -> ProductDTO:
        """
        Crea un nuevo producto.

        Args:
            product_dto (ProductDTO): Datos del producto a crear.

        Returns:
            ProductDTO: Producto creado con su identificador asignado.
        """
        product = Product(
            id=None,
            name=product_dto.name,
            brand=product_dto.brand,
            category=product_dto.category,
            size=product_dto.size,
            color=product_dto.color,
            price=product_dto.price,
            stock=product_dto.stock,
            description=product_dto.description,
        )

        saved_product = self.product_repository.save(product)
        return ProductDTO.model_validate(saved_product)

    def update_product(self, product_id: int, product_dto: ProductDTO) -> ProductDTO:
        """
        Actualiza un producto existente.

        Args:
            product_id (int): Identificador del producto a actualizar.
            product_dto (ProductDTO): Nuevos datos del producto.

        Returns:
            ProductDTO: Producto actualizado.

        Raises:
            ProductNotFoundError: Si el producto no existe.
        """
        existing_product = self.product_repository.get_by_id(product_id)

        if existing_product is None:
            raise ProductNotFoundError(product_id)

        updated_product = Product(
            id=product_id,
            name=product_dto.name,
            brand=product_dto.brand,
            category=product_dto.category,
            size=product_dto.size,
            color=product_dto.color,
            price=product_dto.price,
            stock=product_dto.stock,
            description=product_dto.description,
        )

        saved_product = self.product_repository.save(updated_product)
        return ProductDTO.model_validate(saved_product)

    def delete_product(self, product_id: int) -> bool:
        """
        Elimina un producto por su identificador.

        Args:
            product_id (int): Identificador del producto.

        Returns:
            bool: True si se eliminó correctamente.

        Raises:
            ProductNotFoundError: Si el producto no existe.
        """
        existing_product = self.product_repository.get_by_id(product_id)

        if existing_product is None:
            raise ProductNotFoundError(product_id)

        return self.product_repository.delete(product_id)

    def get_available_products(self) -> list[ProductDTO]:
        """
        Obtiene únicamente los productos con stock disponible.

        Returns:
            list[ProductDTO]: Lista de productos disponibles.
        """
        products = self.product_repository.get_all()
        available_products = [product for product in products if product.is_available()]
        return [ProductDTO.model_validate(product) for product in available_products]
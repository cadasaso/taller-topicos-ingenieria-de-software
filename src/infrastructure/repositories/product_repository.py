from __future__ import annotations

from sqlalchemy.orm import Session

from src.domain.entities import Product
from src.domain.repositories import IProductRepository
from src.infrastructure.db.models import ProductModel


class SQLProductRepository(IProductRepository):
    """
    Implementación concreta del repositorio de productos usando SQLAlchemy.

    Esta clase permite consultar, guardar, actualizar y eliminar productos
    desde la base de datos relacional.
    """

    def __init__(self, db: Session) -> None:
        """
        Inicializa el repositorio con una sesión de base de datos.

        Args:
            db (Session): Sesión activa de SQLAlchemy.
        """
        self.db = db

    def get_all(self) -> list[Product]:
        """
        Obtiene todos los productos almacenados.

        Returns:
            list[Product]: Lista completa de productos.
        """
        models = self.db.query(ProductModel).all()
        return [self._model_to_entity(model) for model in models]

    def get_by_id(self, product_id: int) -> Product | None:
        """
        Busca un producto por su identificador.

        Args:
            product_id (int): Identificador del producto.

        Returns:
            Product | None: Producto encontrado o None si no existe.
        """
        model = self.db.query(ProductModel).filter(ProductModel.id == product_id).first()

        if model is None:
            return None

        return self._model_to_entity(model)

    def get_by_brand(self, brand: str) -> list[Product]:
        """
        Obtiene productos de una marca específica.

        Args:
            brand (str): Marca a consultar.

        Returns:
            list[Product]: Lista de productos de la marca indicada.
        """
        models = (
            self.db.query(ProductModel)
            .filter(ProductModel.brand.ilike(brand))
            .all()
        )
        return [self._model_to_entity(model) for model in models]

    def get_by_category(self, category: str) -> list[Product]:
        """
        Obtiene productos de una categoría específica.

        Args:
            category (str): Categoría a consultar.

        Returns:
            list[Product]: Lista de productos de la categoría indicada.
        """
        models = (
            self.db.query(ProductModel)
            .filter(ProductModel.category.ilike(category))
            .all()
        )
        return [self._model_to_entity(model) for model in models]

    def save(self, product: Product) -> Product:
        """
        Guarda o actualiza un producto.

        Si el producto no tiene ID, se crea un nuevo registro.
        Si ya tiene ID, se actualiza el existente.

        Args:
            product (Product): Entidad de producto a persistir.

        Returns:
            Product: Producto guardado con su estado actualizado.
        """
        if product.id is None:
            model = self._entity_to_model(product)
            self.db.add(model)
            self.db.commit()
            self.db.refresh(model)
            return self._model_to_entity(model)

        existing_model = (
            self.db.query(ProductModel)
            .filter(ProductModel.id == product.id)
            .first()
        )

        if existing_model is None:
            model = self._entity_to_model(product)
            self.db.add(model)
            self.db.commit()
            self.db.refresh(model)
            return self._model_to_entity(model)

        existing_model.name = product.name
        existing_model.brand = product.brand
        existing_model.category = product.category
        existing_model.size = product.size
        existing_model.color = product.color
        existing_model.price = product.price
        existing_model.stock = product.stock
        existing_model.description = product.description

        self.db.commit()
        self.db.refresh(existing_model)

        return self._model_to_entity(existing_model)

    def delete(self, product_id: int) -> bool:
        """
        Elimina un producto por su identificador.

        Args:
            product_id (int): Identificador del producto a eliminar.

        Returns:
            bool: True si se eliminó, False si no existía.
        """
        model = self.db.query(ProductModel).filter(ProductModel.id == product_id).first()

        if model is None:
            return False

        self.db.delete(model)
        self.db.commit()
        return True

    def _model_to_entity(self, model: ProductModel) -> Product:
        """
        Convierte un modelo ORM a una entidad de dominio.

        Args:
            model (ProductModel): Modelo ORM de producto.

        Returns:
            Product: Entidad de dominio equivalente.
        """
        return Product(
            id=model.id,
            name=model.name,
            brand=model.brand,
            category=model.category,
            size=model.size,
            color=model.color,
            price=model.price,
            stock=model.stock,
            description=model.description,
        )

    def _entity_to_model(self, entity: Product) -> ProductModel:
        """
        Convierte una entidad de dominio a un modelo ORM.

        Args:
            entity (Product): Entidad de producto.

        Returns:
            ProductModel: Modelo ORM equivalente.
        """
        return ProductModel(
            id=entity.id,
            name=entity.name,
            brand=entity.brand,
            category=entity.category,
            size=entity.size,
            color=entity.color,
            price=entity.price,
            stock=entity.stock,
            description=entity.description,
        )
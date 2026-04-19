from __future__ import annotations

from sqlalchemy.orm import Session

from src.infrastructure.db.models import ProductModel


def load_initial_data(session: Session) -> None:
    """
    Carga productos iniciales en la base de datos si aún no existen.

    Esta función verifica si la tabla de productos ya tiene registros.
    Si la tabla está vacía, inserta 10 productos de ejemplo para
    que la API tenga datos disponibles desde el inicio.

    Args:
        session (Session): Sesión activa de SQLAlchemy.

    Returns:
        None
    """
    existing_products = session.query(ProductModel).count()

    if existing_products > 0:
        return

    initial_products = [
        ProductModel(
            name="Nike Air Zoom Pegasus 40",
            brand="Nike",
            category="Running",
            size="42",
            color="Negro",
            price=120.0,
            stock=5,
            description="Zapato de running con buena amortiguación y gran comodidad.",
        ),
        ProductModel(
            name="Adidas Ultraboost 21",
            brand="Adidas",
            category="Running",
            size="41",
            color="Blanco",
            price=150.0,
            stock=3,
            description="Modelo ideal para correr largas distancias con excelente respuesta.",
        ),
        ProductModel(
            name="Puma Suede Classic",
            brand="Puma",
            category="Casual",
            size="40",
            color="Azul",
            price=80.0,
            stock=10,
            description="Zapato casual clásico, cómodo y versátil para uso diario.",
        ),
        ProductModel(
            name="Nike Revolution 7",
            brand="Nike",
            category="Running",
            size="43",
            color="Gris",
            price=95.0,
            stock=7,
            description="Zapato ligero para entrenamiento y trote diario.",
        ),
        ProductModel(
            name="Adidas Grand Court",
            brand="Adidas",
            category="Casual",
            size="42",
            color="Blanco",
            price=85.0,
            stock=6,
            description="Diseño casual inspirado en el tenis clásico.",
        ),
        ProductModel(
            name="Puma Smash v2",
            brand="Puma",
            category="Casual",
            size="41",
            color="Negro",
            price=75.0,
            stock=8,
            description="Zapato urbano con estilo minimalista y gran confort.",
        ),
        ProductModel(
            name="Clarks Tilden Walk",
            brand="Clarks",
            category="Formal",
            size="42",
            color="Café",
            price=110.0,
            stock=4,
            description="Zapato formal elegante para oficina y eventos.",
        ),
        ProductModel(
            name="Hush Puppies Derby",
            brand="Hush Puppies",
            category="Formal",
            size="43",
            color="Negro",
            price=130.0,
            stock=2,
            description="Modelo formal con acabado sobrio y plantilla cómoda.",
        ),
        ProductModel(
            name="Reebok Nano X3",
            brand="Reebok",
            category="Training",
            size="42",
            color="Rojo",
            price=140.0,
            stock=5,
            description="Zapato de entrenamiento funcional para gimnasio y cross training.",
        ),
        ProductModel(
            name="New Balance 574",
            brand="New Balance",
            category="Casual",
            size="40",
            color="Gris",
            price=100.0,
            stock=9,
            description="Modelo casual icónico con gran comodidad para el día a día.",
        ),
    ]

    session.add_all(initial_products)
    session.commit()
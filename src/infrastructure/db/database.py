from __future__ import annotations

import os
from collections.abc import Generator
from pathlib import Path

from dotenv import load_dotenv
from sqlalchemy import create_engine
from sqlalchemy.engine import Engine
from sqlalchemy.orm import Session, declarative_base, sessionmaker

load_dotenv()

PROJECT_ROOT = Path(__file__).resolve().parents[3]
DATA_DIR = PROJECT_ROOT / "data"
DATA_DIR.mkdir(parents=True, exist_ok=True)

DATABASE_URL = os.getenv("DATABASE_URL", "sqlite:///./data/ecommerce_chat.db")


def _create_database_engine() -> Engine:
    """
    Crea y configura el motor de conexión a la base de datos.

    Para SQLite se agrega la opción `check_same_thread=False`, que permite
    reutilizar la conexión en el contexto de FastAPI.

    Returns:
        Engine: Motor de SQLAlchemy configurado.
    """
    connect_args = {}

    if DATABASE_URL.startswith("sqlite"):
        connect_args["check_same_thread"] = False

    return create_engine(DATABASE_URL, connect_args=connect_args)


engine = _create_database_engine()

SessionLocal = sessionmaker(
    autocommit=False,
    autoflush=False,
    bind=engine,
)

Base = declarative_base()


def get_db() -> Generator[Session, None, None]:
    """
    Provee una sesión de base de datos para ser usada como dependencia.

    Esta función está diseñada para FastAPI y garantiza que la sesión
    se cierre correctamente al finalizar la petición.

    Yields:
        Session: Sesión activa de SQLAlchemy.
    """
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()


def init_db() -> None:
    """
    Inicializa la base de datos creando las tablas y cargando datos iniciales.

    Esta función:
    1. Importa los modelos ORM para registrarlos en la metadata.
    2. Crea las tablas si no existen.
    3. Carga productos iniciales si la base está vacía.

    Returns:
        None
    """
    from src.infrastructure.db import models  # noqa: F401
    from src.infrastructure.db.init_data import load_initial_data

    Base.metadata.create_all(bind=engine)

    db = SessionLocal()
    try:
        load_initial_data(db)
    finally:
        db.close()
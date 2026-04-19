from __future__ import annotations

from sqlalchemy.orm import Session

from src.domain.entities import ChatMessage
from src.domain.repositories import IChatRepository
from src.infrastructure.db.models import ChatMemoryModel


class SQLChatRepository(IChatRepository):
    """
    Implementación concreta del repositorio de chat usando SQLAlchemy.

    Esta clase permite guardar mensajes, consultar historial conversacional
    y eliminar sesiones almacenadas en la base de datos.
    """

    def __init__(self, db: Session) -> None:
        """
        Inicializa el repositorio con una sesión de base de datos.

        Args:
            db (Session): Sesión activa de SQLAlchemy.
        """
        self.db = db

    def save_message(self, message: ChatMessage) -> ChatMessage:
        """
        Guarda un mensaje en la base de datos.

        Args:
            message (ChatMessage): Mensaje a persistir.

        Returns:
            ChatMessage: Mensaje guardado con su identificador asignado.
        """
        model = self._entity_to_model(message)
        self.db.add(model)
        self.db.commit()
        self.db.refresh(model)
        return self._model_to_entity(model)

    def get_session_history(
        self,
        session_id: str,
        limit: int | None = None,
    ) -> list[ChatMessage]:
        """
        Obtiene el historial de mensajes de una sesión.

        Args:
            session_id (str): Identificador de la sesión.
            limit (int | None): Número máximo de mensajes a retornar.

        Returns:
            list[ChatMessage]: Historial en orden cronológico.
        """
        query = (
            self.db.query(ChatMemoryModel)
            .filter(ChatMemoryModel.session_id == session_id)
            .order_by(ChatMemoryModel.timestamp.asc(), ChatMemoryModel.id.asc())
        )

        if limit is not None:
            models = query.all()[-limit:]
        else:
            models = query.all()

        return [self._model_to_entity(model) for model in models]

    def delete_session_history(self, session_id: str) -> int:
        """
        Elimina todos los mensajes de una sesión.

        Args:
            session_id (str): Identificador de la sesión.

        Returns:
            int: Cantidad de mensajes eliminados.
        """
        query = self.db.query(ChatMemoryModel).filter(
            ChatMemoryModel.session_id == session_id,
        )

        deleted_count = query.count()
        query.delete(synchronize_session=False)
        self.db.commit()

        return deleted_count

    def get_recent_messages(self, session_id: str, count: int) -> list[ChatMessage]:
        """
        Obtiene los últimos mensajes de una sesión.

        Primero consulta los más recientes en orden descendente y luego
        invierte el resultado para entregarlos en orden cronológico.

        Args:
            session_id (str): Identificador de la sesión.
            count (int): Cantidad de mensajes a recuperar.

        Returns:
            list[ChatMessage]: Mensajes recientes en orden cronológico.
        """
        models = (
            self.db.query(ChatMemoryModel)
            .filter(ChatMemoryModel.session_id == session_id)
            .order_by(ChatMemoryModel.timestamp.desc(), ChatMemoryModel.id.desc())
            .limit(count)
            .all()
        )

        models.reverse()
        return [self._model_to_entity(model) for model in models]

    def _model_to_entity(self, model: ChatMemoryModel) -> ChatMessage:
        """
        Convierte un modelo ORM a una entidad de dominio.

        Args:
            model (ChatMemoryModel): Modelo ORM del mensaje.

        Returns:
            ChatMessage: Entidad de dominio equivalente.
        """
        return ChatMessage(
            id=model.id,
            session_id=model.session_id,
            role=model.role,
            message=model.message,
            timestamp=model.timestamp,
        )

    def _entity_to_model(self, entity: ChatMessage) -> ChatMemoryModel:
        """
        Convierte una entidad de dominio a un modelo ORM.

        Args:
            entity (ChatMessage): Entidad de dominio del mensaje.

        Returns:
            ChatMemoryModel: Modelo ORM equivalente.
        """
        return ChatMemoryModel(
            id=entity.id,
            session_id=entity.session_id,
            role=entity.role,
            message=entity.message,
            timestamp=entity.timestamp,
        )
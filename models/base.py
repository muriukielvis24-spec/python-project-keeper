from datetime import datetime


class Entity:
    """Base class for all models. Provides common ID and timestamp behavior."""

    def __init__(self, entity_id: int):
        self._id = entity_id
        self._created_at = datetime.now().strftime("%Y-%m-%d %H:%M:%S")

    @property
    def id(self) -> int:
        return self._id

    @property
    def created_at(self) -> str:
        return self._created_at

    @created_at.setter
    def created_at(self, value: str):
        self._created_at = value

    def to_dict(self) -> dict:
        raise NotImplementedError("Subclasses must implement to_dict()")

    @staticmethod
    def from_dict(data: dict):
        raise NotImplementedError("Subclasses must implement from_dict()")

    def __repr__(self):
        return f"{self.__class__.__name__}(id={self._id})"
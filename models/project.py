from models.base import Entity
from dateutil import parser as date_parser


class Project(Entity):
    """Represents a project assigned to a user. Inherits from Entity."""

    def __init__(self, project_id: int, name: str, description: str,
                 user_id: int, deadline: str = None):
        super().__init__(project_id)
        self._name = name
        self._description = description
        self._user_id = user_id
        self._deadline = self._parse_deadline(deadline)

    def _parse_deadline(self, deadline: str) -> str | None:
        if not deadline:
            return None
        try:
            return date_parser.parse(deadline).strftime("%Y-%m-%d")
        except Exception:
            raise ValueError(f"Invalid deadline format: '{deadline}'. Use YYYY-MM-DD.")

    @property
    def project_id(self) -> int:
        return self._id

    @property
    def name(self) -> str:
        return self._name

    @name.setter
    def name(self, value: str):
        if not value.strip():
            raise ValueError("Project name cannot be empty.")
        self._name = value.strip()

    @property
    def description(self) -> str:
        return self._description

    @property
    def user_id(self) -> int:
        return self._user_id

    @property
    def deadline(self) -> str | None:
        return self._deadline

    def to_dict(self) -> dict:
        return {
            "project_id": self._id,
            "name": self._name,
            "description": self._description,
            "user_id": self._user_id,
            "deadline": self._deadline,
            "created_at": self._created_at
        }

    @staticmethod
    def from_dict(data: dict) -> "Project":
        p = Project(
            project_id=data["project_id"],
            name=data["name"],
            description=data["description"],
            user_id=data["user_id"],
            deadline=data.get("deadline")
        )
        p.created_at = data.get("created_at", p.created_at)
        return p

    def __str__(self):
        deadline_str = f", due {self._deadline}" if self._deadline else ""
        return f"[{self._id}] {self._name}{deadline_str} (user_id={self._user_id})"
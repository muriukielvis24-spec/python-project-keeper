from models.base import Entity


class Task(Entity):
    """Represents a task belonging to a project. Inherits from Entity."""

    def __init__(self, task_id: int, title: str, description: str,
                 project_id: int, completed: bool = False):
        super().__init__(task_id)
        self._title = title
        self._description = description
        self._project_id = project_id
        self._completed = completed

    @property
    def task_id(self) -> int:
        return self._id

    @property
    def title(self) -> str:
        return self._title

    @property
    def description(self) -> str:
        return self._description

    @property
    def project_id(self) -> int:
        return self._project_id

    @property
    def completed(self) -> bool:
        return self._completed

    def mark_complete(self):
        """Mark this task as done."""
        self._completed = True

    def to_dict(self) -> dict:
        return {
            "task_id": self._id,
            "title": self._title,
            "description": self._description,
            "project_id": self._project_id,
            "completed": self._completed,
            "created_at": self._created_at
        }

    @staticmethod
    def from_dict(data: dict) -> "Task":
        t = Task(
            task_id=data["task_id"],
            title=data["title"],
            description=data["description"],
            project_id=data["project_id"],
            completed=data.get("completed", False)
        )
        t.created_at = data.get("created_at", t.created_at)
        return t

    def __str__(self):
        status = "✓" if self._completed else "✗"
        return f"[{self._id}] {self._title} ({status})"
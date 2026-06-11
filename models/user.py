from models.base import Entity


class User(Entity):
    """Represents a system user. Inherits from Entity."""

    def __init__(self, user_id: int, name: str, email: str):
        super().__init__(user_id)
        self._name = name
        self._email = email

    @property
    def user_id(self) -> int:
        return self._id

    @property
    def name(self) -> str:
        return self._name

    @name.setter
    def name(self, value: str):
        if not value.strip():
            raise ValueError("Name cannot be empty.")
        self._name = value.strip()

    @property
    def email(self) -> str:
        return self._email

    @email.setter
    def email(self, value: str):
        if "@" not in value:
            raise ValueError("Invalid email address.")
        self._email = value.strip()

    def to_dict(self) -> dict:
        return {
            "user_id": self._id,
            "name": self._name,
            "email": self._email,
            "created_at": self._created_at
        }

    @staticmethod
    def from_dict(data: dict) -> "User":
        user = User(
            user_id=data["user_id"],
            name=data["name"],
            email=data["email"]
        )
        user.created_at = data.get("created_at", user.created_at)
        return user

    def __str__(self):
        return f"[{self._id}] {self._name} <{self._email}>"
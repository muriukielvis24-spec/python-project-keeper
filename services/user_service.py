from models.user import User
from services.file_handler import load, save, next_id
from utils.logger import get_logger
from utils.validators import validate_email, validate_not_empty

logger = get_logger(__name__)
FILE = "users.json"


def get_all_users() -> list[User]:
    return [User.from_dict(u) for u in load(FILE)]


def get_user_by_id(user_id: int) -> User | None:
    for u in get_all_users():
        if u.user_id == user_id:
            return u
    logger.debug(f"User ID {user_id} not found.")
    return None


def create_user(name: str, email: str) -> User:
    name = validate_not_empty(name, "Name")
    email = validate_email(email)

    # Check for duplicate email
    if any(u.email == email for u in get_all_users()):
        raise ValueError(f"A user with email '{email}' already exists.")

    data = load(FILE)
    user = User(user_id=next_id(data, "user_id"), name=name, email=email)
    data.append(user.to_dict())
    save(FILE, data)
    logger.info(f"Created user: {user}")
    return user


def delete_user(user_id: int) -> bool:
    data = load(FILE)
    new_data = [u for u in data if u["user_id"] != user_id]
    if len(new_data) == len(data):
        logger.warning(f"Delete failed: User ID {user_id} not found.")
        return False
    save(FILE, new_data)
    logger.info(f"Deleted user ID {user_id}.")
    return True
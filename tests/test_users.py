import os
import json
import pytest
from services import user_service as us
from services.file_handler import DATA_DIR

USER_FILE = os.path.join(DATA_DIR, "users.json")

def setup_function():
    os.makedirs(DATA_DIR, exist_ok=True)
    with open(USER_FILE, "w") as f:
        json.dump([], f)

def test_create_user():
    user = us.create_user("Alice", "alice@example.com")
    assert user.name == "Alice"
    assert user.user_id == 1

def test_create_user_invalid_email():
    with pytest.raises(ValueError):
        us.create_user("Bob", "not-an-email")

def test_create_user_empty_name():
    with pytest.raises(ValueError):
        us.create_user("  ", "bob@example.com")

def test_get_all_users():
    us.create_user("Alice", "alice@example.com")
    us.create_user("Bob", "bob@example.com")
    assert len(us.get_all_users()) == 2

def test_get_user_by_id():
    us.create_user("Alice", "alice@example.com")
    assert us.get_user_by_id(1).name == "Alice"

def test_delete_user():
    us.create_user("Alice", "alice@example.com")
    assert us.delete_user(1) is True
    assert us.get_user_by_id(1) is None

def test_delete_nonexistent_user():
    assert us.delete_user(999) is False
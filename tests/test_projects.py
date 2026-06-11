import os
import json
import pytest
from services import project_service as ps
from services.file_handler import DATA_DIR

PROJECT_FILE = os.path.join(DATA_DIR, "projects.json")

def setup_function():
    os.makedirs(DATA_DIR, exist_ok=True)
    with open(PROJECT_FILE, "w") as f:
        json.dump([], f)

def test_create_project():
    p = ps.create_project("Website", "Build a website", user_id=1)
    assert p.name == "Website"
    assert p.project_id == 1

def test_create_project_empty_name():
    with pytest.raises(ValueError):
        ps.create_project("  ", "desc", user_id=1)

def test_get_all_projects():
    ps.create_project("Website", "desc", user_id=1)
    ps.create_project("App", "desc", user_id=2)
    assert len(ps.get_all_projects()) == 2

def test_get_projects_by_user():
    ps.create_project("Website", "desc", user_id=1)
    ps.create_project("App", "desc", user_id=2)
    assert len(ps.get_projects_by_user(1)) == 1

def test_search_projects():
    ps.create_project("Website Redesign", "Redesign site", user_id=1)
    ps.create_project("Mobile App", "Build app", user_id=2)
    assert len(ps.search_projects("website")) == 1

def test_delete_project():
    ps.create_project("Website", "desc", user_id=1)
    assert ps.delete_project(1) is True
    assert ps.get_project_by_id(1) is None

def test_delete_nonexistent_project():
    assert ps.delete_project(999) is False
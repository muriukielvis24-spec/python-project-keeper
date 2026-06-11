import os
import json
import pytest
from services import task_service as ts
from services.file_handler import DATA_DIR

TASK_FILE = os.path.join(DATA_DIR, "tasks.json")

def setup_function():
    os.makedirs(DATA_DIR, exist_ok=True)
    with open(TASK_FILE, "w") as f:
        json.dump([], f)

def test_create_task():
    t = ts.create_task("Design homepage", "Wireframes", project_id=1)
    assert t.title == "Design homepage"
    assert t.completed is False

def test_create_task_empty_title():
    with pytest.raises(ValueError):
        ts.create_task("  ", "desc", project_id=1)

def test_get_tasks_by_project():
    ts.create_task("Task 1", "desc", project_id=1)
    ts.create_task("Task 2", "desc", project_id=1)
    ts.create_task("Task 3", "desc", project_id=2)
    assert len(ts.get_tasks_by_project(1)) == 2

def test_complete_task():
    ts.create_task("Task", "desc", project_id=1)
    assert ts.complete_task(1) is True
    assert ts.get_tasks_by_project(1)[0].completed is True

def test_delete_task():
    ts.create_task("Task", "desc", project_id=1)
    assert ts.delete_task(1) is True
    assert ts.get_tasks_by_project(1) == []

def test_delete_nonexistent_task():
    assert ts.delete_task(999) is False

def test_mark_complete_method():
    t = ts.create_task("Task", "desc", project_id=1)
    t.mark_complete()
    assert t.completed is True
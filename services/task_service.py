from models.task import Task
from services.file_handler import load, save, next_id
from utils.logger import get_logger
from utils.validators import validate_not_empty

logger = get_logger(__name__)
FILE = "tasks.json"


def get_all_tasks() -> list[Task]:
    return [Task.from_dict(t) for t in load(FILE)]


def get_tasks_by_project(project_id: int) -> list[Task]:
    return [t for t in get_all_tasks() if t.project_id == project_id]


def create_task(title: str, description: str, project_id: int) -> Task:
    title = validate_not_empty(title, "Title")
    description = validate_not_empty(description, "Description")

    data = load(FILE)
    task = Task(
        task_id=next_id(data, "task_id"),
        title=title,
        description=description,
        project_id=project_id
    )
    data.append(task.to_dict())
    save(FILE, data)
    logger.info(f"Created task: {task}")
    return task


def complete_task(task_id: int) -> bool:
    data = load(FILE)
    for t in data:
        if t["task_id"] == task_id:
            t["completed"] = True
            save(FILE, data)
            logger.info(f"Task ID {task_id} marked complete.")
            return True
    logger.warning(f"Complete failed: Task ID {task_id} not found.")
    return False


def delete_task(task_id: int) -> bool:
    data = load(FILE)
    new_data = [t for t in data if t["task_id"] != task_id]
    if len(new_data) == len(data):
        logger.warning(f"Delete failed: Task ID {task_id} not found.")
        return False
    save(FILE, new_data)
    logger.info(f"Deleted task ID {task_id}.")
    return True
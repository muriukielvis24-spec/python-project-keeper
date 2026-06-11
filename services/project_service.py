from models.project import Project
from services.file_handler import load, save, next_id
from utils.logger import get_logger
from utils.validators import validate_not_empty

logger = get_logger(__name__)
FILE = "projects.json"


def get_all_projects() -> list[Project]:
    return [Project.from_dict(p) for p in load(FILE)]


def get_project_by_id(project_id: int) -> Project | None:
    for p in get_all_projects():
        if p.project_id == project_id:
            return p
    return None


def get_projects_by_user(user_id: int) -> list[Project]:
    return [p for p in get_all_projects() if p.user_id == user_id]


def search_projects(keyword: str) -> list[Project]:
    keyword = validate_not_empty(keyword, "Keyword").lower()
    return [
        p for p in get_all_projects()
        if keyword in p.name.lower() or keyword in p.description.lower()
    ]


def create_project(name: str, description: str, user_id: int,
                   deadline: str = None) -> Project:
    name = validate_not_empty(name, "Project name")
    description = validate_not_empty(description, "Description")

    data = load(FILE)
    project = Project(
        project_id=next_id(data, "project_id"),
        name=name,
        description=description,
        user_id=user_id,
        deadline=deadline
    )
    data.append(project.to_dict())
    save(FILE, data)
    logger.info(f"Created project: {project}")
    return project


def delete_project(project_id: int) -> bool:
    data = load(FILE)
    new_data = [p for p in data if p["project_id"] != project_id]
    if len(new_data) == len(data):
        logger.warning(f"Delete failed: Project ID {project_id} not found.")
        return False
    save(FILE, new_data)
    logger.info(f"Deleted project ID {project_id}.")
    return True
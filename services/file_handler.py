import json
import os
import shutil
from utils.logger import get_logger

logger = get_logger(__name__)

DATA_DIR = os.path.join(os.path.dirname(os.path.dirname(__file__)), "data")
BACKUP_DIR = os.path.join(DATA_DIR, "backups")


def _get_path(filename: str) -> str:
    return os.path.join(DATA_DIR, filename)


def _ensure_dirs():
    os.makedirs(DATA_DIR, exist_ok=True)
    os.makedirs(BACKUP_DIR, exist_ok=True)


def load(filename: str) -> list:
    """Load JSON data from file. Returns empty list if file missing or corrupt."""
    _ensure_dirs()
    path = _get_path(filename)
    if not os.path.exists(path):
        logger.debug(f"{filename} not found. Returning empty list.")
        return []
    try:
        with open(path, "r", encoding="utf-8") as f:
            data = json.load(f)
            logger.debug(f"Loaded {len(data)} records from {filename}.")
            return data
    except json.JSONDecodeError as e:
        logger.error(f"Corrupt JSON in {filename}: {e}. Returning empty list.")
        return []
    except OSError as e:
        logger.error(f"Could not read {filename}: {e}")
        raise


def save(filename: str, data: list):
    """Save data to JSON file with a backup of the previous version."""
    _ensure_dirs()
    path = _get_path(filename)

    # Back up existing file before overwriting
    if os.path.exists(path):
        backup_path = os.path.join(BACKUP_DIR, f"{filename}.bak")
        shutil.copy2(path, backup_path)
        logger.debug(f"Backed up {filename} to {backup_path}.")

    try:
        with open(path, "w", encoding="utf-8") as f:
            json.dump(data, f, indent=2, ensure_ascii=False)
            logger.debug(f"Saved {len(data)} records to {filename}.")
    except OSError as e:
        logger.error(f"Could not write to {filename}: {e}")
        raise


def next_id(data: list, id_field: str) -> int:
    """Generate next available integer ID."""
    if not data:
        return 1
    return max(item[id_field] for item in data) + 1
import re
from dateutil import parser as date_parser


def validate_email(email: str) -> str:
    """Validates and returns cleaned email or raises ValueError."""
    pattern = r"^[\w\.-]+@[\w\.-]+\.\w{2,}$"
    if not re.match(pattern, email.strip()):
        raise ValueError(f"Invalid email: '{email}'")
    return email.strip()


def validate_not_empty(value: str, field: str = "Field") -> str:
    """Ensures a string is not blank."""
    if not value or not value.strip():
        raise ValueError(f"{field} cannot be empty.")
    return value.strip()


def validate_date(date_str: str) -> str:
    """Parses and returns a normalized YYYY-MM-DD date string."""
    try:
        return date_parser.parse(date_str).strftime("%Y-%m-%d")
    except Exception:
        raise ValueError(f"Invalid date: '{date_str}'. Use YYYY-MM-DD.")
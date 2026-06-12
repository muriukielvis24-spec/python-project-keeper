# Project Keeper

A modular CLI tool for managing users, projects, and tasks — built with Python.

## Setup
pip install -r requirements.txt

## Usage
python main.py user add --name "Alice" --email "alice@example.com"
python main.py user list
python main.py project add --name "Website" --description "Redesign" --user-id 1
python main.py project list
python main.py project by-user 1
python main.py project search website
python main.py task add --title "Wireframes" --description "Draw mockups" --project-id 1
python main.py task list 1
python main.py task complete 1

## Run Tests
pytest tests/ -v

## Project Structure
- models/     → User, Project, Task classes (inherit from Entity)
- services/   → Business logic + file I/O
- cli/        → argparse CLI with subcommands
- utils/      → Validators and logger
- tests/      → pytest unit tests
- data/       → Auto-generated JSON files
- logs/       → Auto-generated debug logs ---

## ⚙️ Requirements

- Python 3.10 or higher
- pip or pipenv

---

## 🚀 Installation

### Option 1 — Using pip

```bash
# 1. Clone the repository
git clone https://github.com/yourusername/project-keeper.git
cd project-keeper

# 2. (Optional) Create a virtual environment
python -m venv venv
source venv/bin/activate        # Mac/Linux
venv\Scripts\activate           # Windows

# 3. Install dependencies
pip install -r requirements.txt
```

### Option 2 — Using pipenv

```bash
# 1. Install pipenv if you don't have it
pip install pipenv

# 2. Clone and enter the project
git clone https://github.com/yourusername/project-keeper.git
cd project-keeper

# 3. Install dependencies and activate shell
pipenv install
pipenv shell
```

---

## 💻 Usage

All commands follow this pattern:

```bash
python main.py <command> <subcommand> [options]
```

### User Commands

| Command | Description |
|---|---|
| `python main.py user add` | Create a new user (interactive) |
| `python main.py user add --name "Alice" --email "alice@example.com"` | Create with flags |
| `python main.py user list` | View all users |
| `python main.py user delete <id>` | Delete a user by ID |

### Project Commands

| Command | Description |
|---|---|
| `python main.py project add` | Create a new project (interactive) |
| `python main.py project add --name "Website" --description "Redesign" --user-id 1` | Create with flags |
| `python main.py project list` | View all projects |
| `python main.py project by-user <user_id>` | View projects for a specific user |
| `python main.py project search <keyword>` | Search projects by keyword |
| `python main.py project delete <id>` | Delete a project by ID |

### Task Commands

| Command | Description |
|---|---|
| `python main.py task add` | Create a new task (interactive) |
| `python main.py task add --title "Wireframes" --description "Draw mockups" --project-id 1` | Create with flags |
| `python main.py task list <project_id>` | View tasks for a project |
| `python main.py task complete <id>` | Mark a task as complete |
| `python main.py task delete <id>` | Delete a task by ID |

---

## 🧪 Examples

### Creating a user and assigning a project

```bash
# Step 1 — Create a user
python main.py user add --name "Alice" --email "alice@example.com"
# ✓ Created: [1] Alice <alice@example.com>

# Step 2 — Create a project for that user
python main.py project add --name "Website Redesign" --description "Redesign the company site" --user-id 1 --deadline 2025-12-31
# ✓ Created: [1] Website Redesign, due 2025-12-31 (user_id=1)

# Step 3 — Add a task to the project
python main.py task add --title "Design Wireframes" --description "Create initial mockups" --project-id 1
# ✓ Created: [1] Design Wireframes (✗)

# Step 4 — Mark the task complete
python main.py task complete 1
# ✓ Task ID 1 marked complete.

# Step 5 — Search for projects
python main.py project search website
```

---

## 🧪 Running Tests

```bash
# Run all tests
pytest tests/ -v

# Run with coverage report
pytest tests/ -v --cov=services --cov=models --cov-report=term-missing
```

Expected output:---

## 📋 Logging & Debugging

Project Keeper automatically logs all activity                                                  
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
- logs/       → Auto-generated debug logs
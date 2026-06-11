

import argparse
import sys
from rich.console import Console
from rich.table import Table
from rich.prompt import Prompt
from rich import print as rprint
import services.user_service as us
import services.project_service as ps
import services.task_service as ts
from utils.logger import get_logger

console = Console()
logger = get_logger(__name__)


def handle_error(e: Exception):
    rprint(f"  [bold red]Error:[/bold red] {e}")
    logger.error(str(e))


# ── Users ──────────────────────────────────────────────────────────────────

def cmd_user_add(args):
    try:
        name = args.name or Prompt.ask("  Name")
        email = args.email or Prompt.ask("  Email")
        user = us.create_user(name, email)
        rprint(f"  [green]✓ Created:[/green] {user}")
    except Exception as e:
        handle_error(e)


def cmd_user_list(args):
    users = us.get_all_users()
    if not users:
        rprint("  [yellow]No users found.[/yellow]")
        return
    table = Table(title="Users", show_lines=True)
    table.add_column("ID", style="cyan", justify="right")
    table.add_column("Name")
    table.add_column("Email")
    table.add_column("Created At")
    for u in users:
        table.add_row(str(u.user_id), u.name, u.email, u.created_at)
    console.print(table)


def cmd_user_delete(args):
    try:
        uid = int(args.id)
        if us.delete_user(uid):
            rprint(f"  [green]✓ Deleted user ID {uid}.[/green]")
        else:
            rprint(f"  [red]User ID {uid} not found.[/red]")
    except ValueError as e:
        handle_error(e)


# ── Projects ───────────────────────────────────────────────────────────────

def _print_projects(projects):
    if not projects:
        rprint("  [yellow]No projects found.[/yellow]")
        return
    table = Table(title="Projects", show_lines=True)
    table.add_column("ID", style="cyan", justify="right")
    table.add_column("Name")
    table.add_column("Description")
    table.add_column("User ID")
    table.add_column("Deadline")
    table.add_column("Created At")
    for p in projects:
        table.add_row(str(p.project_id), p.name, p.description,
                      str(p.user_id), p.deadline or "-", p.created_at)
    console.print(table)


def cmd_project_add(args):
    try:
        name = args.name or Prompt.ask("  Project name")
        desc = args.description or Prompt.ask("  Description")
        uid = int(args.user_id or Prompt.ask("  User ID"))
        deadline = args.deadline or Prompt.ask("  Deadline (YYYY-MM-DD, optional)", default="")
        project = ps.create_project(name, desc, uid, deadline or None)
        rprint(f"  [green]✓ Created:[/green] {project}")
    except Exception as e:
        handle_error(e)


def cmd_project_list(args):
    _print_projects(ps.get_all_projects())


def cmd_project_by_user(args):
    try:
        uid = int(args.user_id)
        user = us.get_user_by_id(uid)
        if not user:
            rprint(f"  [red]User ID {uid} not found.[/red]")
            return
        rprint(f"\n  Projects for [bold]{user.name}[/bold]:")
        _print_projects(ps.get_projects_by_user(uid))
    except ValueError as e:
        handle_error(e)


def cmd_project_search(args):
    try:
        keyword = args.keyword or Prompt.ask("  Keyword")
        _print_projects(ps.search_projects(keyword))
    except Exception as e:
        handle_error(e)


def cmd_project_delete(args):
    try:
        pid = int(args.id)
        if ps.delete_project(pid):
            rprint(f"  [green]✓ Deleted project ID {pid}.[/green]")
        else:
            rprint(f"  [red]Project ID {pid} not found.[/red]")
    except ValueError as e:
        handle_error(e)


# ── Tasks ──────────────────────────────────────────────────────────────────

def cmd_task_add(args):
    try:
        title = args.title or Prompt.ask("  Title")
        desc = args.description or Prompt.ask("  Description")
        pid = int(args.project_id or Prompt.ask("  Project ID"))
        task = ts.create_task(title, desc, pid)
        rprint(f"  [green]✓ Created:[/green] {task}")
    except Exception as e:
        handle_error(e)


def cmd_task_list(args):
    try:
        pid = int(args.project_id)
        tasks = ts.get_tasks_by_project(pid)
        if not tasks:
            rprint("  [yellow]No tasks found.[/yellow]")
            return
        table = Table(title=f"Tasks for Project {pid}", show_lines=True)
        table.add_column("ID", style="cyan", justify="right")
        table.add_column("Title")
        table.add_column("Description")
        table.add_column("Done")
        table.add_column("Created At")
        for t in tasks:
            done = "[green]✓[/green]" if t.completed else "[red]✗[/red]"
            table.add_row(str(t.task_id), t.title, t.description, done, t.created_at)
        console.print(table)
    except ValueError as e:
        handle_error(e)


def cmd_task_complete(args):
    try:
        tid = int(args.id)
        if ts.complete_task(tid):
            rprint(f"  [green]✓ Task ID {tid} marked complete.[/green]")
        else:
            rprint(f"  [red]Task ID {tid} not found.[/red]")
    except ValueError as e:
        handle_error(e)


def cmd_task_delete(args):
    try:
        tid = int(args.id)
        if ts.delete_task(tid):
            rprint(f"  [green]✓ Deleted task ID {tid}.[/green]")
        else:
            rprint(f"  [red]Task ID {tid} not found.[/red]")
    except ValueError as e:
        handle_error(e)


# ── Argparse Setup ─────────────────────────────────────────────────────────

def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(
        prog="project-keeper",
        description="📁 Project Keeper — Manage users, projects, and tasks from the CLI."
    )
    subparsers = parser.add_subparsers(dest="command", help="Available commands")

    # ── user ──
    user_parser = subparsers.add_parser("user", help="Manage users")
    user_sub = user_parser.add_subparsers(dest="subcommand")

    u_add = user_sub.add_parser("add", help="Create a new user")
    u_add.add_argument("--name", help="User's full name")
    u_add.add_argument("--email", help="User's email address")

    user_sub.add_parser("list", help="List all users")

    u_del = user_sub.add_parser("delete", help="Delete a user by ID")
    u_del.add_argument("id", help="User ID to delete")

    # ── project ──
    proj_parser = subparsers.add_parser("project", help="Manage projects")
    proj_sub = proj_parser.add_subparsers(dest="subcommand")

    p_add = proj_sub.add_parser("add", help="Create a new project")
    p_add.add_argument("--name", help="Project name")
    p_add.add_argument("--description", help="Project description")
    p_add.add_argument("--user-id", dest="user_id", help="Assign to user ID")
    p_add.add_argument("--deadline", help="Deadline (YYYY-MM-DD)")

    proj_sub.add_parser("list", help="List all projects")

    p_user = proj_sub.add_parser("by-user", help="List projects for a user")
    p_user.add_argument("user_id", help="User ID")

    p_search = proj_sub.add_parser("search", help="Search projects by keyword")
    p_search.add_argument("keyword", nargs="?", help="Search keyword")

    p_del = proj_sub.add_parser("delete", help="Delete a project by ID")
    p_del.add_argument("id", help="Project ID to delete")

    # ── task ──
    task_parser = subparsers.add_parser("task", help="Manage tasks")
    task_sub = task_parser.add_subparsers(dest="subcommand")

    t_add = task_sub.add_parser("add", help="Create a new task")
    t_add.add_argument("--title", help="Task title")
    t_add.add_argument("--description", help="Task description")
    t_add.add_argument("--project-id", dest="project_id", help="Assign to project ID")

    t_list = task_sub.add_parser("list", help="List tasks for a project")
    t_list.add_argument("project_id", help="Project ID")

    t_complete = task_sub.add_parser("complete", help="Mark a task as complete")
    t_complete.add_argument("id", help="Task ID")

    t_del = task_sub.add_parser("delete", help="Delete a task by ID")
    t_del.add_argument("id", help="Task ID to delete")

    return parser


COMMAND_MAP = {
    ("user", "add"): cmd_user_add,
    ("user", "list"): cmd_user_list,
    ("user", "delete"): cmd_user_delete,
    ("project", "add"): cmd_project_add,
    ("project", "list"): cmd_project_list,
    ("project", "by-user"): cmd_project_by_user,
    ("project", "search"): cmd_project_search,
    ("project", "delete"): cmd_project_delete,
    ("task", "add"): cmd_task_add,
    ("task", "list"): cmd_task_list,
    ("task", "complete"): cmd_task_complete,
    ("task", "delete"): cmd_task_delete,
}


def main_menu():
    parser = build_parser()
    args = parser.parse_args()

    if not args.command:
        parser.print_help()
        sys.exit(0)

    subcommand = getattr(args, "subcommand", None)
    handler = COMMAND_MAP.get((args.command, subcommand))

    if handler:
        handler(args)
    else:
        # Print help for the relevant subparser
        parser.parse_args([args.command, "--help"])
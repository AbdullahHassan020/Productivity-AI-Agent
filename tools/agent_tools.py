from langchain_core.tools import tool

from tools.task_manager import (
    add_task,
    list_tasks,
    complete_task,
    delete_task
)

from tools.note_manager import (
    add_note,
    get_notes
)


@tool
def create_task(
    title: str,
    description: str = "",
    priority: str = "Medium"
):
    """Create a new task."""

    return add_task(
        title,
        description,
        priority
    )


@tool
def show_tasks():
    """Return all tasks."""

    return str(
        list_tasks()
    )


@tool
def finish_task(
    task_id: int
):
    """Mark task completed."""

    return complete_task(task_id)


@tool
def remove_task(
    task_id: int
):
    """Delete a task."""

    return delete_task(task_id)


@tool
def create_note(
    title: str,
    content: str
):
    """Save a note."""

    return add_note(
        title,
        content
    )


@tool
def show_notes():
    """Return all notes."""

    return str(
        get_notes()
    )


TOOLS = [

    create_task,

    show_tasks,

    finish_task,

    remove_task,

    create_note,

    show_notes

]
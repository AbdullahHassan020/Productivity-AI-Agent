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


def execute_tool(user_input: str):

    text = user_input.lower()

    # -----------------------------
    # Show Tasks
    # -----------------------------

    if "show task" in text or "list task" in text:

        return str(list_tasks())

    # -----------------------------
    # Show Notes
    # -----------------------------

    if "show note" in text or "list note" in text:

        return str(get_notes())

    return None
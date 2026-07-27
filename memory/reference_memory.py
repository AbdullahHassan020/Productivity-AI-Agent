from memory.session_memory import (
    get_recent_tasks,
    get_recent_notes
)


def resolve_task_reference(text: str):

    tasks = get_recent_tasks()

    if not tasks:
        return None

    text = text.lower()

    positions = {
        "first": 0,
        "second": 1,
        "third": 2,
        "fourth": 3,
        "fifth": 4,
        "sixth": 5,
        "seventh": 6,
        "eighth": 7,
        "ninth": 8,
        "tenth": 9,
    }

    for word, index in positions.items():

        if word in text:

            if index < len(tasks):
                return tasks[index]

            return None

    if "last" in text:
        return tasks[-1]

    return None


def resolve_note_reference(text: str):

    notes = get_recent_notes()

    if not notes:
        return None

    text = text.lower()

    positions = {
        "first": 0,
        "second": 1,
        "third": 2,
        "fourth": 3,
        "fifth": 4,
        "sixth": 5,
        "seventh": 6,
        "eighth": 7,
        "ninth": 8,
        "tenth": 9,
    }

    for word, index in positions.items():

        if word in text:

            if index < len(notes):
                return notes[index]

            return None

    if "last" in text:
        return notes[-1]

    return None
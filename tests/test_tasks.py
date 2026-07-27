from tools.task_manager import (
    add_task,
    list_tasks,
    complete_task,
    delete_task,
    pending_count,
    completed_count,
)


def test_create_task():

    before = len(list_tasks())

    add_task("Pytest Task")

    after = len(list_tasks())

    assert after == before + 1


def test_list_tasks():

    tasks = list_tasks()

    assert isinstance(tasks, list)


def test_complete_task():

    add_task("Complete Me")

    task_id = list_tasks()[0][0]

    complete_task(task_id)

    tasks = list_tasks()

    assert tasks[0][3] == "Completed"


def test_delete_task():

    add_task("Delete Me")

    task_id = list_tasks()[0][0]

    delete_task(task_id)

    ids = [t[0] for t in list_tasks()]

    assert task_id not in ids


def test_pending_completed_counts():

    assert pending_count() >= 0

    assert completed_count() >= 0
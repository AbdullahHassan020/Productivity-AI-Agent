from database.database import initialize_database
from tools.task_manager import list_tasks


def test_database_initializes():

    initialize_database()

    assert isinstance(list_tasks(), list)


def test_database_persistence():

    initialize_database()

    tasks = list_tasks()

    assert tasks is not None
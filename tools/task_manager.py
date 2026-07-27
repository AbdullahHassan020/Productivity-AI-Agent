import sqlite3

DB_PATH = "data/agent.db"


def _connect():
    return sqlite3.connect(DB_PATH)


def add_task(title: str, description: str = "", priority: str = "Medium"):

    conn = _connect()
    cursor = conn.cursor()

    cursor.execute(
        """
        INSERT INTO tasks(title, description, status, priority)
        VALUES (?, ?, ?, ?)
        """,
        (
            title,
            description,
            "Pending",
            priority
        )
    )

    conn.commit()
    conn.close()

    return "Task created successfully."


def list_tasks():

    conn = _connect()

    cursor = conn.cursor()

    cursor.execute(
        """
        SELECT
            id,
            title,
            description,
            status,
            priority
        FROM tasks
        ORDER BY id DESC
        """
    )

    rows = cursor.fetchall()

    conn.close()

    return rows

def complete_task(task_id: int):

    conn = _connect()

    cursor = conn.cursor()

    cursor.execute(

        """
        UPDATE tasks
        SET status='Completed'
        WHERE id=?
        """,

        (task_id,)

    )

    conn.commit()

    conn.close()

    return "Task completed."


def delete_task(task_id: int):

    conn = _connect()

    cursor = conn.cursor()

    cursor.execute(

        """
        DELETE FROM tasks
        WHERE id=?
        """,

        (task_id,)

    )

    conn.commit()

    conn.close()

    return "Task deleted."
def get_pending_tasks():

    conn = _connect()

    cursor = conn.cursor()

    cursor.execute(
        """
        SELECT
            title,
            priority
        FROM tasks
        WHERE status='Pending'
        ORDER BY id
        """
    )

    rows = cursor.fetchall()

    conn.close()

    return rows

def pending_count():

    conn = _connect()

    cursor = conn.cursor()

    cursor.execute(
        """
        SELECT COUNT(*)
        FROM tasks
        WHERE status='Pending'
        """
    )

    count = cursor.fetchone()[0]

    conn.close()

    return count


def completed_count():

    conn = _connect()

    cursor = conn.cursor()

    cursor.execute(
        """
        SELECT COUNT(*)
        FROM tasks
        WHERE status='Completed'
        """
    )

    count = cursor.fetchone()[0]

    conn.close()

    return count
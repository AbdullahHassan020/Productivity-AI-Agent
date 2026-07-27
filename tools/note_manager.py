import sqlite3

DB_PATH = "data/agent.db"


def add_note(title, content):

    conn = sqlite3.connect(DB_PATH)
    cursor = conn.cursor()

    cursor.execute(
        """
        INSERT INTO notes
        (
            title,
            content
        )
        VALUES (?, ?)
        """,
        (
            title,
            content
        )
    )

    conn.commit()
    conn.close()


def get_notes():

    conn = sqlite3.connect(DB_PATH)
    cursor = conn.cursor()

    cursor.execute(
        """
        SELECT
            id,
            title,
            content,
            created_at
        FROM notes
        ORDER BY id DESC
        """
    )

    notes = cursor.fetchall()

    conn.close()

    return notes


def search_notes(keyword):

    conn = sqlite3.connect(DB_PATH)
    cursor = conn.cursor()

    cursor.execute(
        """
        SELECT
            id,
            title,
            content,
            created_at
        FROM notes
        WHERE
            title LIKE ?
            OR content LIKE ?
        ORDER BY id DESC
        """,
        (
            f"%{keyword}%",
            f"%{keyword}%"
        )
    )

    notes = cursor.fetchall()

    conn.close()

    return notes


def delete_note(note_id):

    conn = sqlite3.connect(DB_PATH)
    cursor = conn.cursor()

    cursor.execute(
        """
        DELETE FROM notes
        WHERE id=?
        """,
        (note_id,)
    )

    conn.commit()
    conn.close()


def note_count():

    conn = sqlite3.connect(DB_PATH)
    cursor = conn.cursor()

    cursor.execute(
        """
        SELECT COUNT(*)
        FROM notes
        """
    )

    count = cursor.fetchone()[0]

    conn.close()

    return count
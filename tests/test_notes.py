from tools.note_manager import (
    add_note,
    get_notes,
    search_notes,
)


def test_add_note():

    before = len(get_notes())

    add_note("Pytest", "Testing note")

    after = len(get_notes())

    assert after == before + 1


def test_get_notes():

    notes = get_notes()

    assert isinstance(notes, list)


def test_search_note():

    add_note("LangGraph", "Framework")

    results = search_notes("LangGraph")

    assert len(results) > 0
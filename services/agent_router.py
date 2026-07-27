import streamlit as st
from logs.logger import log_execution
from memory.reference_memory import resolve_task_reference
from tools.task_manager import complete_task
from utils.execution_guard import ExecutionGuard
from utils.error_handler import get_error


from memory.session_memory import (
    remember_tasks,
    remember_notes,
    remember_tool,
    remember_request
)

from tools.task_manager import (
    add_task,
    list_tasks,
    get_pending_tasks
)

from tools.note_manager import (
    add_note,
    get_notes,
    search_notes
)

guard = ExecutionGuard()

def execute_tool(user_message: str):

    text = user_message.lower().strip()


    if not text:

        return get_error("EMPTY_INPUT")

        # ------------------------------------
    # Reset execution guard for this request
    # ------------------------------------

    guard.reset()

    # Maximum agent steps

    if not guard.allow_next_step():
        return "⚠ Agent stopped because the maximum execution steps were reached."
    
    # =====================================================
    # SHOW TASKS
    # =====================================================

    if any(keyword in text for keyword in [
        "show tasks",
        "list tasks",
        "my tasks"
    ]):
        
        if not guard.allow_tool_call("Show Tasks"):
            return "⚠ Duplicate Show Tasks request detected."

        tasks = list_tasks()

        remember_tasks(tasks)
        remember_tool("Show Tasks")
        remember_request(user_message)

        if not tasks:

            log_execution(
                user_request=user_message,
                tool="Show Tasks",
                result="No tasks found"
            )

            return "You have no tasks."

        response = "## 📋 Your Tasks\n\n"

        for task in tasks:

            response += (
                "---\n\n"
                f"### 📌 {task[1]}\n\n"
                f"📝 **Description:** {task[2] if task[2] else 'No description'}\n\n"
                f"🟡 **Priority:** {task[4]}\n\n"
                f"📍 **Status:** {task[3]}\n\n"
            )

        log_execution(
            user_request=user_message,
            tool="Show Tasks",
            result="Returned task list"
        )

        return response

    # =====================================================
    # CREATE TASK (Explicit)
    # =====================================================

    if text.startswith("create task:"):

        title = user_message.split(":", 1)[1].strip()

        if not guard.allow_tool_call("Create Task"):
            return "⚠ Duplicate Create Task request detected."

        add_task(
            title,
            "",
            "Medium"
        )

        remember_tool("Create Task")
        remember_request(user_message)

        log_execution(
            user_request=user_message,
            tool="Create Task",
            result=f'Task "{title}" created'
        )

        return f'✅ Task "{title}" created successfully.'

    # =====================================================
    # CREATE TASK (Natural Language)
    # =====================================================

    task_phrases = [
        "i need to",
        "i have to",
        "remind me to",
        "todo",
        "task"
    ]

    for phrase in task_phrases:

        if text.startswith(phrase):

            title = user_message[len(phrase):].strip()

            if title:

                if not guard.allow_tool_call("Create Task"):
                    return "⚠ Duplicate Create Task request detected."

                add_task(
                    title,
                    "",
                    "Medium"
                )

                remember_tool("Create Task")
                remember_request(user_message)

                log_execution(
                    user_request=user_message,
                    tool="Create Task",
                    result=f'Task "{title}" created'
                )

                return f'✅ Task "{title}" created successfully.'

    # =====================================================
    # SHOW NOTES
    # =====================================================

    if any(keyword in text for keyword in [
        "show notes",
        "list notes",
        "my notes"
    ]):
        
        if not guard.allow_tool_call("Show Notes"):
            return "⚠ Duplicate Show Notes request detected."

        notes = get_notes()

        remember_notes(notes)
        remember_tool("Show Notes")
        remember_request(user_message)

        if not notes:

            log_execution(
                user_request=user_message,
                tool="Show Notes",
                result="No notes found"
            )

            return "You have no notes."

        response = "## 📝 Your Notes\n\n"

        for note in notes:

            response += (
                "---\n\n"
                f"### 📝 {note[1]}\n\n"
                f"{note[2]}\n\n"
                f"📅 {note[3]}\n\n"
            )

        log_execution(
            user_request=user_message,
            tool="Show Notes",
            result="Returned notes"
        )

        return response

    # =====================================================
    # SEARCH NOTES
    # =====================================================

    if text.startswith("search note") or text.startswith("find note"):

        keyword = user_message.split(" ", 2)[-1].strip()

        if not guard.allow_tool_call("Search Notes"):
            return "⚠ Duplicate Search Notes request detected."

        notes = search_notes(keyword)

        if not notes:

            return f'No notes found containing "{keyword}".'

        response = f'## 🔍 Notes matching "{keyword}"\n\n'

        for note in notes:

            response += (
                "---\n\n"
                f"### 📝 {note[1]}\n\n"
                f"{note[2]}\n\n"
                f"📅 {note[3]}\n\n"
            )

        remember_notes(notes)
        remember_tool("Search Notes")
        remember_request(user_message)

        log_execution(
            user_request=user_message,
            tool="Search Notes",
            result=f'Found {len(notes)} notes'
        )

        return response
    

    # =====================================================
    # CREATE NOTE (Explicit)
    # =====================================================

    if text.startswith("create note:"):

        content = user_message.split(":", 1)[1].strip()

        if not guard.allow_tool_call("Create Note"):
            return "⚠ Duplicate Create Note request detected."

        add_note(
            "Quick Note",
            content
        )

        remember_tool("Create Note")
        remember_request(user_message)

        log_execution(
            user_request=user_message,
            tool="Create Note",
            result="Note created"
        )

        return "✅ Note saved successfully."

    # =====================================================
    # CREATE NOTE (Natural Language)
    # =====================================================

    note_phrases = [
        "remember that",
        "remember",
        "take a note",
        "save this note"
    ]

    for phrase in note_phrases:

        if text.startswith(phrase):

            content = user_message[len(phrase):].strip()

            if content:

                if not guard.allow_tool_call("Create Note"):
                    return "⚠ Duplicate Create Note request detected."

                add_note(
                    "Quick Note",
                    content
                )

                remember_tool("Create Note")
                remember_request(user_message)

                log_execution(
                    user_request=user_message,
                    tool="Create Note",
                    result="Note created"
                )

                return "✅ Note saved successfully."
            
    # ====================================
    # COMPLETE TASK FROM MEMORY
    # ====================================

    if (
        "complete" in text
        or "done" in text
        or "mark" in text
    ):

        task = resolve_task_reference(text)

        if task is not None:

            task_id = task[0]
            task_title = task[1]

            if not guard.allow_tool_call("Complete Task"):
                return "⚠ Duplicate Complete Task request detected."

            complete_task(task_id)

            remember_tool("Complete Task")
            remember_request(user_message)

            log_execution(
                user_request=user_message,
                tool="Complete Task",
                result=f'Task "{task_title}" completed'
            )

            return f'✅ Task "{task_title}" has been marked as completed.'

        return (
            "I couldn't determine which task you meant.\n\n"
            "Examples:\n"
            "- Complete the first task\n"
            "- Complete the second task\n"
            "- Complete the fourth task\n"
            "- Complete the fifth task\n"
            "- Complete the last task"
        )
    
    # =====================================================
    # DAILY PLANNER
    # =====================================================

    if any(keyword in text for keyword in [
        "plan my day",
        "daily plan",
        "today's plan",
        "schedule my day"
    ]):
        
        if not guard.allow_tool_call("Daily Planner"):
            return "⚠ Duplicate Daily Planner request detected."
    
        tasks = get_pending_tasks()

        remember_tasks(tasks)
        remember_tool("Daily Planner")
        remember_request(user_message)

        if not tasks:

            log_execution(
                user_request=user_message,
                tool="Daily Planner",
                result="No pending tasks"
            )

            return "🎉 You have no pending tasks."

        response = "## 📅 Today's Plan\n\n"

        hour = 9

        for title, priority in tasks:

            response += (
                f"🕘 **{hour:02d}:00** — {title} ({priority} Priority)\n\n"
            )

            hour += 2

        response += "\n🚀 **Have a productive day!**"

        log_execution(
            user_request=user_message,
            tool="Daily Planner",
            result="Generated daily schedule"
        )

        return response

   # =====================================================
    # NO TOOL MATCHED
    # =====================================================

    # Let the LLM answer general questions.
    return None
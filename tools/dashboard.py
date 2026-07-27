import streamlit as st

from tools.task_manager import (
    list_tasks,
    pending_count,
    completed_count
)

from tools.note_manager import (
    note_count,
    get_notes
)


def dashboard():

    # =====================================================
    # Header
    # =====================================================

    st.title("📊 Workspace Dashboard")

    st.caption(
        "Welcome to your AI-powered productivity workspace."
    )

    st.divider()

    # =====================================================
    # Statistics
    # =====================================================

    tasks = list_tasks()

    total_tasks = len(tasks)
    pending = pending_count()
    completed = completed_count()
    notes_count = note_count()

    completion_rate = 0

    if total_tasks > 0:
        completion_rate = round(
            (completed / total_tasks) * 100
        )

    col1, col2, col3, col4 = st.columns(4)

    col1.metric(
        "📋 Total Tasks",
        total_tasks
    )

    col2.metric(
        "🟡 Pending",
        pending
    )

    col3.metric(
        "🟢 Completed",
        completed
    )

    col4.metric(
        "📝 Notes",
        notes_count
    )

    st.divider()

    # =====================================================
    # Productivity Progress
    # =====================================================

    st.subheader("📈 Productivity Progress")

    st.progress(
        completion_rate / 100
    )

    st.write(
        f"**Completion Rate:** {completion_rate}%"
    )

    st.divider()

    # =====================================================
    # Recent Tasks
    # =====================================================

    st.subheader("📌 Recent Tasks")

    if not tasks:

        st.info(
            "No tasks available yet."
        )

    else:

        for task in tasks[:5]:

            icon = "🟢" if task[3] == "Completed" else "🟡"

            with st.container(border=True):

                st.markdown(
                    f"### {icon} {task[1]}"
                )

                st.write(
                    task[2] if task[2] else "_No description_"
                )

                c1, c2 = st.columns(2)

                c1.markdown(
                    f"**Priority:** {task[4]}"
                )

                c2.markdown(
                    f"**Status:** {task[3]}"
                )

    st.divider()

    # =====================================================
    # Recent Notes
    # =====================================================

    st.subheader("📝 Recent Notes")

    notes = get_notes()

    if not notes:

        st.info(
            "No notes available."
        )

    else:

        for note in notes[:3]:

            with st.container(border=True):

                st.markdown(
                    f"### 📝 {note[1]}"
                )

                st.write(
                    note[2][:120]
                )

                st.caption(
                    note[3]
                )

    st.divider()

    # =====================================================
    # Workspace Summary
    # =====================================================

    st.subheader("📌 Workspace Summary")

    if total_tasks == 0:

        st.warning(
            "Create your first task to start tracking productivity."
        )

    elif pending == 0:

        st.success(
            "🎉 Excellent! All tasks are completed."
        )

    else:

        st.info(
            f"You currently have **{pending} pending task(s)**."
        )

    st.divider()

    # =====================================================
    # System Status
    # =====================================================

    st.subheader("🤖 System Status")

    left, right = st.columns(2)

    with left:

        st.success("🧠 Session Memory")

        st.success("📜 Execution Logging")

        st.success("🧩 Reference Memory")

    with right:

        st.success("🛡 Error Handling")

        st.success("⚙️ Execution Guard")

        st.success("🤖 AI Agent Ready")

    st.divider()

    # =====================================================
    # Quick Actions
    # =====================================================

    st.subheader("⚡ Quick Actions")

    c1, c2, c3 = st.columns(3)

    with c1:

        if st.button(
            "📋 Manage Tasks",
            use_container_width=True
        ):
            st.toast(
                "Open the Tasks page from the sidebar."
            )

    with c2:

        if st.button(
            "📝 Manage Notes",
            use_container_width=True
        ):
            st.toast(
                "Open the Notes page from the sidebar."
            )

    with c3:

        if st.button(
            "🤖 Open AI Agent",
            use_container_width=True
        ):
            st.toast(
                "Open the AI Agent page from the sidebar."
            )

    st.divider()

    st.caption(
        "AI Engineering Internship • Week 3"
    )
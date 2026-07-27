import streamlit as st

from tools.task_manager import (
    add_task,
    list_tasks,
    complete_task,
    delete_task
)


def task_manager_ui():

    st.title("📋 Task Manager")

    # ---------------------------------------
    # Add Task
    # ---------------------------------------

    with st.expander("➕ Add New Task", expanded=True):

        title = st.text_input("Task Title")

        description = st.text_area("Description")

        priority = st.selectbox(
            "Priority",
            [
                "High",
                "Medium",
                "Low"
            ]
        )

        if st.button("Add Task"):

            if title.strip() == "":

                st.warning("Task title cannot be empty.")

            else:

                add_task(
                    title,
                    description,
                    priority
                )

                st.success("Task added successfully.")

                st.rerun()

    st.divider()

    # ---------------------------------------
    # Display Tasks
    # ---------------------------------------

    tasks = list_tasks()

    if len(tasks) == 0:

        st.info("No tasks available.")

        return

    for task in tasks:

        task_id = task[0]
        title = task[1]
        description = task[2]
        status = task[3]
        priority = task[4]

        with st.container(border=True):

            st.subheader(title)

            if description:
                st.write(description)

            st.write(f"🟡 **Priority:** {priority}")

            if status == "Completed":
                st.write("🟢 **Status:** Completed")
            else:
                st.write("⏳ **Status:** Pending")

            col1, col2 = st.columns(2)

            with col1:

                if status != "Completed":

                    if st.button(
                        "✅ Complete",
                        key=f"complete_{task_id}"
                    ):

                        complete_task(task_id)

                        st.rerun()

            with col2:

                if st.button(
                    "🗑 Delete",
                    key=f"delete_{task_id}"
                ):

                    delete_task(task_id)

                    st.rerun()
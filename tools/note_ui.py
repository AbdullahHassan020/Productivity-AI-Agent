import streamlit as st

from tools.note_manager import (
    add_note,
    get_notes,
    delete_note
)


def notes_ui():

    st.header("📝 Notes")

    with st.expander("Add Note", expanded=True):

        title = st.text_input("Title")

        content = st.text_area("Content")

        if st.button("Save Note"):

            if title.strip() == "" or content.strip() == "":

                st.warning("Please fill all fields.")

            else:

                add_note(
                    title,
                    content
                )

                st.success("Note saved.")

                st.rerun()

    st.divider()

    notes = get_notes()

    if len(notes) == 0:

        st.info("No notes yet.")

        return

    for note in notes:

        with st.container(border=True):

            st.subheader(note[1])

            st.write(note[2])

            st.caption(note[3])

            if st.button(
                "Delete",
                key=f"note_{note[0]}"
            ):

                delete_note(
                    note[0]
                )

                st.rerun()
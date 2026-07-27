import streamlit as st


def approval_ui():

    if "pending_action" not in st.session_state:
        return

    action = st.session_state.pending_action

    st.warning("⚠ Human Approval Required")

    st.markdown(f"### Tool: {action['tool']}")

    st.json(action["arguments"])

    st.info(action["effect"])

    col1, col2 = st.columns(2)

    with col1:

        if st.button("✅ Approve"):

            st.session_state.last_action = action

            st.session_state.approval_result = True

            st.session_state.pending_action = None

            st.rerun()

    with col2:

        if st.button("❌ Reject"):

            st.session_state.approval_result = False

            st.session_state.pending_action = None

            st.rerun()
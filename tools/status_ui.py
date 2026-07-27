import streamlit as st


def initialize_status():

    if "agent_status" not in st.session_state:
        st.session_state.agent_status = "🟢 Ready"


def set_status(status):

    st.session_state.agent_status = status


def status_panel():

    st.subheader("🤖 Agent Status")

    st.info(st.session_state.agent_status)
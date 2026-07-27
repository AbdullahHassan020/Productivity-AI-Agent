import streamlit as st


def initialize_memory():

    if "memory" not in st.session_state:

        st.session_state.memory = {

            "recent_tasks": [],
            "recent_notes": [],
            "preferences": {},
            "last_tool": None,
            "last_user_request": ""
        }


# ----------------------------------
# Tasks
# ----------------------------------

def remember_tasks(tasks):

    initialize_memory()

    st.session_state.memory["recent_tasks"] = tasks


def get_recent_tasks():

    initialize_memory()

    return st.session_state.memory["recent_tasks"]


# ----------------------------------
# Notes
# ----------------------------------

def remember_notes(notes):

    initialize_memory()

    st.session_state.memory["recent_notes"] = notes


def get_recent_notes():

    initialize_memory()

    return st.session_state.memory["recent_notes"]


# ----------------------------------
# Last Tool
# ----------------------------------

def remember_tool(tool):

    initialize_memory()

    st.session_state.memory["last_tool"] = tool


def last_tool():

    initialize_memory()

    return st.session_state.memory["last_tool"]


# ----------------------------------
# Last User Request
# ----------------------------------

def remember_request(request):

    initialize_memory()

    st.session_state.memory["last_user_request"] = request


def last_request():

    initialize_memory()

    return st.session_state.memory["last_user_request"]
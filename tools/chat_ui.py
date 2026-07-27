import streamlit as st

from src.graph import graph
from services.agent_router import execute_tool
from utils.error_handler import get_error

from tools.status_ui import (
    initialize_status,
    status_panel,
    set_status
)


def chat_ui():

    # =====================================
    # Page Header
    # =====================================

    st.title("🤖 Productivity AI Agent")

    st.caption(
        "AI-powered productivity assistant with memory, execution logging, and intelligent task management."
    )

    st.divider()

    # =====================================
    # Agent Overview
    # =====================================

    c1, c2, c3 = st.columns(3)

    with c1:
        st.metric("🧠 Session Memory", "Active")

    with c2:
        st.metric("⚙️ Tools", "8+")

    with c3:
        st.metric("📜 Execution Logs", "Enabled")

    st.divider()

    # =====================================
    # Agent Status
    # =====================================

    initialize_status()
    status_panel()

    st.divider()

    # =====================================
    # Session Initialization
    # =====================================

    if "messages" not in st.session_state:
        st.session_state.messages = []

    # =====================================
    # Conversation Statistics
    # =====================================

    user_messages = sum(
        1 for m in st.session_state.messages
        if m["role"] == "user"
    )

    assistant_messages = sum(
        1 for m in st.session_state.messages
        if m["role"] == "assistant"
    )

    col1, col2 = st.columns(2)

    col1.metric(
        "💬 User Messages",
        user_messages
    )

    col2.metric(
        "🤖 Assistant Responses",
        assistant_messages
    )

    st.divider()

    # =====================================
    # Welcome Message
    # =====================================

    if len(st.session_state.messages) == 0:

        st.info(
"""
# 👋 Welcome to Productivity AI Agent

### Available Capabilities

✅ Create Tasks

✅ Show Tasks

✅ Complete Tasks

✅ Create Notes

✅ Search Notes

✅ Show Notes

✅ Generate Daily Plans

✅ Session Memory

✅ Reference Memory

✅ Execution History

---

### Try these commands

• Create task: Finish Week 3 Assignment

• Show tasks

• Complete the fourth task

• Create note: LangGraph is amazing

• Search note LangGraph

• Show notes

• Plan my day
"""
        )

    # =====================================
    # Conversation History
    # =====================================

    for msg in st.session_state.messages:

        with st.chat_message(msg["role"]):
            st.markdown(msg["content"])

    # =====================================
    # Chat Input
    # =====================================

    st.markdown("### 💬 Chat with your AI Agent")

    prompt = st.chat_input(
        "Ask about tasks, notes, or your daily plan..."
    )

    if not prompt:
        return

    st.session_state.messages.append(
        {
            "role": "user",
            "content": prompt
        }
    )

    with st.chat_message("user"):
        st.markdown(prompt)

    # =====================================
    # Agent Thinking
    # =====================================

    set_status("🧠 Thinking...")

    # =====================================
    # Process Request
    # =====================================

    try:

        tool_response = execute_tool(prompt)

        if tool_response is not None:

            answer = tool_response

        else:

            with st.spinner("🤖 Thinking..."):

                result = graph.invoke(
                    {
                        "messages": st.session_state.messages
                    }
                )

                answer = result["messages"][-1]["content"]

    except TimeoutError:

        answer = get_error("TIMEOUT")

    except ValueError:

        answer = get_error("INVALID_ARGUMENT")

    except ConnectionError:

        answer = get_error("API")

    except Exception as e:

        answer = f"ERROR:\n\n{type(e).__name__}\n\n{e}"

    # =====================================
    # Finished
    # =====================================

    set_status("✅ Finished")

    # =====================================
    # Assistant Response
    # =====================================

    with st.chat_message("assistant"):
        st.markdown(answer)

    st.session_state.messages.append(
        {
            "role": "assistant",
            "content": answer
        }
    )

    # =====================================
    # Ready
    # =====================================

    set_status("🟢 Ready")
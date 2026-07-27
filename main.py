import streamlit as st

from database.database import initialize_database
from tools.dashboard import dashboard
from tools.task_ui import task_manager_ui
from tools.note_ui import notes_ui
from tools.chat_ui import chat_ui
from tools.history_ui import history_ui


# ---------------------------------------
# Initialize Database
# ---------------------------------------

initialize_database()

# ---------------------------------------
# Streamlit Configuration
# ---------------------------------------

st.set_page_config(
    page_title="Productivity AI Agent",
    page_icon="🤖",
    layout="wide"
)

# ---------------------------------------
# Header
# ---------------------------------------

st.title("🤖 Productivity AI Agent")

st.caption(
    "Week 3 AI Engineering Project"
)

st.divider()

# ---------------------------------------
# Sidebar
# ---------------------------------------

from datetime import datetime

# ---------------------------------------
# Sidebar
# ---------------------------------------

with st.sidebar:

    st.image(
        "https://img.icons8.com/color/96/artificial-intelligence.png",
        width=70
    )

    st.title("Productivity AI Agent")

    st.caption("AI Engineering Internship")

    st.success("Version 1.0")

    st.divider()

    st.markdown("### 📌 Navigation")

    page = st.radio(
        "",
        [
            "🏠 Dashboard",
            "📋 Tasks",
            "📝 Notes",
            "🤖 AI Agent",
            "📜 Execution History"
        ]
    )

    st.divider()

    st.markdown("### 📊 Project")

    st.write("✅ SQLite Database")
    st.write("✅ LangGraph")
    st.write("✅ Streamlit")
    st.write("✅ Session Memory")
    st.write("✅ Execution Logs")

    st.divider()

    st.caption(
        f"📅 {datetime.now().strftime('%d %B %Y')}"
    )

    st.caption(
        f"🕒 {datetime.now().strftime('%I:%M %p')}"
    )

    st.divider()

    st.caption("Built with ❤️ using Python")

# ---------------------------------------
# Pages
# ---------------------------------------

if page == "🏠 Dashboard":

    dashboard()

elif page == "📋 Tasks":

    task_manager_ui()

elif page == "📝 Notes":

    notes_ui()

elif page == "🤖 AI Agent":

    chat_ui()

elif page == "📜 Execution History":

    history_ui()

# ---------------------------------------
# Footer
# ---------------------------------------

st.divider()

st.caption(
    "Built with ❤️ using Streamlit • SQLite • LangGraph • OpenRouter"
)
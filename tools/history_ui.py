import json
import os
import streamlit as st

LOG_FILE = "logs/execution_log.json"


def history_ui():

    st.title("📜 Execution History")

    if not os.path.exists(LOG_FILE):

        st.info("No execution history found.")

        return

    with open(LOG_FILE, "r") as f:

        try:
            logs = json.load(f)
        except:
            logs = []

    if len(logs) == 0:

        st.info("No execution history available.")

        return

    # Show newest first
    logs.reverse()

    st.write(f"### Total Executions: {len(logs)}")

    st.divider()

    for i, log in enumerate(logs):

        with st.expander(
            f"#{len(logs)-i} • {log['tool']} • {log['time']}"
        ):

            st.markdown("### 👤 User Request")

            st.write(log["request"])

            st.markdown("### 🔧 Tool Used")

            st.write(log["tool"])

            st.markdown("### ✅ Status")

            st.success(log["status"])

            st.markdown("### 📄 Result")

            st.write(log["result"])
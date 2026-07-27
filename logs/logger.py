import json
import os
from datetime import datetime

LOG_FILE = "logs/execution_log.json"


def log_execution(
    user_request,
    tool,
    result,
    status="Success"
):

    os.makedirs("logs", exist_ok=True)

    log = {

        "time": datetime.now().strftime(
            "%Y-%m-%d %H:%M:%S"
        ),

        "request": user_request,

        "tool": tool,

        "status": status,

        "result": result

    }

    logs = []

    if os.path.exists(LOG_FILE):

        with open(LOG_FILE, "r") as f:

            try:
                logs = json.load(f)
            except:
                logs = []

    logs.append(log)

    with open(LOG_FILE, "w") as f:

        json.dump(
            logs,
            f,
            indent=4
        )
import json
import os
from datetime import datetime

HISTORY_FILE = "execution_history.json"


def save_execution(test_case, execution_result):

    record = {
        "timestamp": datetime.now().strftime("%Y-%m-%d %H:%M:%S"),
        "title": test_case.get("title"),
        "steps": test_case.get("steps"),
        "expected": test_case.get("expected"),
        "execution_result": execution_result
    }

    if os.path.exists(HISTORY_FILE):
        with open(HISTORY_FILE, "r") as f:
            data = json.load(f)
    else:
        data = []

    data.append(record)

    with open(HISTORY_FILE, "w") as f:
        json.dump(data, f, indent=4)


def get_history():
    if os.path.exists(HISTORY_FILE):
        with open(HISTORY_FILE, "r") as f:
            return json.load(f)
    return []
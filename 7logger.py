from datetime import datetime

LOG_FILE = "system_logs.txt"


def write_log(message):
    time = datetime.now().strftime("%Y-%m-%d %H:%M")
    with open(LOG_FILE, "a", encoding="utf-8") as file:
        file.write(f"[{time}] {message}\n")

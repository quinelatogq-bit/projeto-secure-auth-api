from datetime import datetime

LOG_FILE = "logs/security.log"


def log_event(event: str):
    timestamp = datetime.utcnow().strftime("%Y-%m-%d %H:%M:%S")

    log_message = f"[{timestamp}] {event}\n"

    with open(LOG_FILE, "a") as file:
        file.write(log_message)

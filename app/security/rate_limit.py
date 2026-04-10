from datetime import datetime, timedelta

login_attempts = {}

MAX_ATTEMPTS = 5
BLOCK_TIME_MINUTES = 2


def check_login_attempts(username: str):
    data = login_attempts.get(username)

    if not data:
        return True

    if data["blocked_until"]:
        if datetime.utcnow() < data["blocked_until"]:
            return False
        else:
            data["attempts"] = 0
            data["blocked_until"] = None

    return True


def register_failed_attempt(username: str):
    data = login_attempts.setdefault(username, {
        "attempts": 0,
        "blocked_until": None
    })

    data["attempts"] += 1

    if data["attempts"] >= MAX_ATTEMPTS:
        data["blocked_until"] = datetime.utcnow() + timedelta(minutes=BLOCK_TIME_MINUTES)


def reset_attempts(username: str):
    if username in login_attempts:
        login_attempts[username] = {
            "attempts": 0,
            "blocked_until": None
        }

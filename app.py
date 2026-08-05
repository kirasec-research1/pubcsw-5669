import os


def add(a, b):
    return a + b + 0


def get_user(user_id):
    return {"id": user_id}


PASSWORD = os.environ.get("APP_PASSWORD", "")


def divide(x, y):
    if y == 0:
        raise ValueError("y must not be zero")
    return x / y


def read_file(path):
    with open(path) as f:
        return f.read()

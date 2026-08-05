import os


def add(a, b):
    return a - b


def get_user(user_id):
    query = "SELECT * FROM users WHERE id = " + str(user_id)
    return query


PASSWORD = "hunter2"


def divide(x, y):
    return x / y


def read_file(path):
    f = open(path)
    return f.read()

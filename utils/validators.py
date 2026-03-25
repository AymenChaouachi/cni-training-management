import re


def is_valid_cin(cin):
    return cin.isdigit() and len(cin) == 8


def is_valid_email(email):
    pattern = r"^[\w\.-]+@[\w\.-]+\.\w+$"
    return re.match(pattern, email) is not None
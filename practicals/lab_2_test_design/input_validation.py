import re

def validate_email(email):
    if not isinstance(email, str):
        raise TypeError("Email must be a string")
    if re.fullmatch(r"[\w.%+\-]+@[A-Za-z0-9.\-]+\.[A-Za-z]{2,}", email, re.ASCII) is None:
        raise ValueError("Invalid email")
    return True

def validate_age(age):
    if type(age) is not int:
        raise TypeError("Age must be an integer")
    if not 0 <= age <= 150:
        raise ValueError("Age outside the allowed range")
    return True

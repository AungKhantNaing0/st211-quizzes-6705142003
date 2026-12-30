def is_valid_login(username, password):
    # This exercise checks only whether both fields are present, not authentication.
    return bool(username) and bool(password)

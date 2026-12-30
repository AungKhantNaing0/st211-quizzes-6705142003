def send_email(to, subject):
    # Stub: no real email is sent in this practical.
    raise NotImplementedError("Mail service is not configured")

def notify_user(user_email):
    send_email(user_email, "Welcome!")
    return f"Notified {user_email}"

def is_valid_password(pw):
    return len(pw) >= 8 and any(c.isdigit() for c in pw)

def is_valid_username(un):
    return len(un) >= 5 and un.isalnum()

def is_valid_email(email):
    if email.count("@") != 1:
        return False
    name, domain = email.split("@")
    return len(name) > 0 and "." in domain[1:-1]
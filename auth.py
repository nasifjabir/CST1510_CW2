"""
auth.py - Week 9: register and log in from the terminal.

Passwords are hashed with bcrypt.
Users are stored in DATA/users.txt (one line per user: username,hash)

Run with: python auth.py
"""

from pathlib import Path
import bcrypt

USERS_FILE = Path(__file__).parent / "DATA" / "users.txt"


def generate_hash(password):
    """Turn a password into a bcrypt hash and return it as text."""
    byte_password = password.encode("utf-8")
    salt = bcrypt.gensalt()
    hashed = bcrypt.hashpw(byte_password, salt)
    return hashed.decode("utf-8")


def is_valid_hash(password, hashed):
    """Return True if the password matches the stored hash."""
    return bcrypt.checkpw(
        password.encode("utf-8"),
        hashed.encode("utf-8")
    )


def user_exists(username, path=USERS_FILE):
    """Return True if the username is already registered."""
    if not path.exists():
        return False

    with open(path, "r") as file:
        for line in file:
            stored_name, _ = line.strip().split(",", 1)
            if stored_name.lower() == username.lower():
                return True
    return False


def register_user(username, password, path=USERS_FILE):
    """
    Register a new user.
    Returns (True, message) on success or (False, message) on failure.
    """
    username = username.strip()

    if username == "" or "," in username:
        return False, "Username cannot be empty or contain a comma."

    if len(password) < 8:
        return False, "Password must be at least 8 characters."

    if user_exists(username, path):
        return False, "That username is already taken."

    path.parent.mkdir(exist_ok=True)

    with open(path, "a") as file:
        file.write(f"{username},{generate_hash(password)}\n")

    return True, "Registered. You can log in now."


def login_user(username, password, path=USERS_FILE):
    """
    Check username and password.
    Returns (True, message) on success or (False, message) on failure.
    """
    if path.exists():
        with open(path, "r") as file:
            for line in file:
                stored_name, stored_hash = line.strip().split(",", 1)
                if stored_name.lower() == username.strip().lower():
                    if is_valid_hash(password, stored_hash):
                        return True, "Welcome back!"
                    break

    # Same message for both wrong username and wrong password (on purpose)
    return False, "Wrong username or password."


def main():
    """Simple menu to test register and login."""
    while True:
        print("\n1. Register")
        print("2. Log in")
        print("3. Exit")
        choice = input("> ")

        if choice == "3":
            print("Goodbye!")
            break

        if choice in ("1", "2"):
            name = input("Username: ")
            password = input("Password: ")

            if choice == "1":
                ok, message = register_user(name, password)
            else:
                ok, message = login_user(name, password)

            print(("OK: " if ok else "NO: ") + message)


if __name__ == "__main__":
    main()
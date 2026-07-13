import bcrypt
import sqlite3

conn = sqlite3.connect("chatbot.db", check_same_thread=False)
cursor = conn.cursor()


def register_user(username, password):

    # Check if username already exists
    cursor.execute(
        "SELECT * FROM users WHERE username=?",
        (username,)
    )

    if cursor.fetchone():
        return False, "Username already exists."

    # Hash password
    hashed_password = bcrypt.hashpw(
        password.encode(),
        bcrypt.gensalt()
    )

    cursor.execute(
        """
        INSERT INTO users(username, password)
        VALUES(?, ?)
        """,
        (
            username,
            hashed_password.decode()
        )
    )

    conn.commit()

    return True, "Registration successful."


def login_user(username, password):

    cursor.execute(
        "SELECT password FROM users WHERE username=?",
        (username,)
    )

    result = cursor.fetchone()

    if result is None:
        return False

    stored_password = result[0]

    return bcrypt.checkpw(
        password.encode(),
        stored_password.encode()
    )
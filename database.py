import sqlite3

conn = sqlite3.connect("chatbot.db", check_same_thread=False)
cursor = conn.cursor()

# ---------------- USERS TABLE ----------------

cursor.execute("""
CREATE TABLE IF NOT EXISTS users(
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    username TEXT UNIQUE,
    password TEXT
)
""")

# ---------------- CHATS TABLE ----------------

cursor.execute("""
CREATE TABLE IF NOT EXISTS chats(
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    username TEXT,
    role TEXT,
    message TEXT,
    time TEXT
)
""")

conn.commit()

# ================= USERS =================

def create_user(username, password):
    try:
        cursor.execute(
            "INSERT INTO users(username,password) VALUES(?,?)",
            (username, password)
        )
        conn.commit()
        return True
    except:
        return False


def login_user(username, password):
    cursor.execute(
        "SELECT * FROM users WHERE username=? AND password=?",
        (username, password)
    )
    return cursor.fetchone()


# ================= CHATS =================

def save_message(username, role, message, time):
    cursor.execute(
        """
        INSERT INTO chats(username,role,message,time)
        VALUES(?,?,?,?)
        """,
        (username, role, message, time)
    )
    conn.commit()


def load_messages(username):
    cursor.execute(
        """
        SELECT role,message,time
        FROM chats
        WHERE username=?
        ORDER BY id
        """,
        (username,)
    )
    return cursor.fetchall()


def clear_messages(username):
    cursor.execute(
        "DELETE FROM chats WHERE username=?",
        (username,)
    )
    conn.commit()
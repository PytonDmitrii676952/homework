import sqlite3
from pathlib import Path

# connect = sqlite3.connect("coders.db")
# cursor = connect.cursor()

# cursor.execute('''
#     CREATE TABLE IF NOT EXISTS users (
#         id INTEGER PRIMARY KEY,
#         email TEXT,
#         level TEXT,
#         projects INTEGER
#     )
# ''')


# cursor.execute(
#     "INSERT INTO users (email, level, projects) VALUES (?, ?, ?)",
#     ('email@example.com', 'beginner', 0)
# )

# cursor.execute(
#     "INSERT INTO users (email, level, projects) VALUES (?, ?, ?)",
#     ('another@example.com', 'intermediate', 5)
# )

# cursor.execute(
#     "INSERT INTO users (email, level, projects) VALUES (?, ?, ?)",
#     ('third@example.com', 'advanced', 10)
# )

# connect.commit()

# cursor.execute("SELECT * FROM users")
# users = cursor.fetchall()
# for user in users:
#     print(user)

# connect.close()
DB_DIR = Path(__file__).resolve().parent / "database"
DB_DIR.mkdir(exist_ok=True)
DB_NAME = DB_DIR / "coders.db"
def create_table():
    connection = sqlite3.connect(DB_NAME)
    cursor = connection.cursor()

    cursor.execute('''
        CREATE TABLE IF NOT EXISTS applications (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            telegram_id INTEGER NOT NULL,
            email TEXT NOT NULL,
            level TEXT NOT NULL,
            projects INTEGER NOT NULL
        )
    ''')
    connection.commit()
    connection.close()

def save_application(telegram_id, email, level, projects):
    connection = sqlite3.connect(DB_NAME)
    cursor = connection.cursor()

    cursor.execute("""
        INSERT INTO applications
        (telegram_id, email, level, projects)
          VALUES (?, ?, ?, ?)
    """),(telegram_id, email, level, projects)
    
    connection.commit()
    connection.close()
import sqlite3

connect = sqlite3.connect("users.db")
cursor = connect.cursor()

cursor.execute('''
    CREATE TABLE IF NOT EXISTS users (
        id INTEGER PRIMARY KEY,
        email TEXT,
        level TEXT,
        projects INTEGER
    )
''')

cursor.execute(
    "INSERT INTO users (email, level, projects) VALUES (?, ?, ?)",
    ('email@example.com', 'beginner', 0)
)

cursor.execute(
    "INSERT INTO users (email, level, projects) VALUES (?, ?, ?)",
    ('another@example.com', 'intermediate', 5)
)

cursor.execute(
    "INSERT INTO users (email, level, projects) VALUES (?, ?, ?)",
    ('third@example.com', 'advanced', 10)
)

connect.commit()

cursor.execute("SELECT * FROM users")
users = cursor.fetchall()
for user in users:
    print(user)

connect.close()
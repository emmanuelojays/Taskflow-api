import sqlite3

connection = sqlite3.connect("taskflow.db")

cursor = connection.cursor()

cursor.execute("""
    CREATE TABLE IF NOT EXISTS tasks (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        title TEXT NOT NULL,
        description TEXT DEFAULT '',
        completed INTEGER NOT NULL DEFAULT 0
    )
""")

connection.commit()

connection.close()

print("Tasks table created successfully")
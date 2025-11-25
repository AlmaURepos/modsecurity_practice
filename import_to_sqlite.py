import sqlite3
import json
import os

DB_FILE = os.path.join(os.path.dirname(__file__), "posts.db")
JSON_FILE = os.path.join(os.path.dirname(__file__), "data.json")

def create_table():
    conn = sqlite3.connect(DB_FILE)
    c = conn.cursor()
    c.execute("""
        CREATE TABLE IF NOT EXISTS posts (
            id INTEGER PRIMARY KEY,
            userId INTEGER,
            title TEXT,
            body TEXT
        )
    """)
    conn.commit()
    conn.close()

def import_data():
    with open(JSON_FILE, "r", encoding="utf-8") as f:
        data = json.load(f)
    conn = sqlite3.connect(DB_FILE)
    c = conn.cursor()
    c.execute("DELETE FROM posts")
    for item in data:
        c.execute(
            "INSERT INTO posts (id, userId, title, body) VALUES (?, ?, ?, ?)",
            (item["id"], item["userId"], item["title"], item["body"])
        )
    conn.commit()
    conn.close()

if __name__ == "__main__":
    create_table()
    import_data()
    print("Импорт завершён.")

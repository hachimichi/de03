from flask import Flask
import psycopg2
import os
import sqlite3

app = Flask(__name__)

@app.route("/")
def home():
    url = os.getenv("DATABASE_URL")

    if url:
        conn = psycopg2.connect(url)
    else:
        conn = sqlite3.connect("users.db")

    cur = conn.cursor()

    cur.execute("""
        CREATE TABLE IF NOT EXISTS users (
            id INTEGER PRIMARY KEY,
            name VARCHAR(100)
        )
    """)

    cur.execute("""
        INSERT INTO users VALUES (1, 'Nguyen Minh Hoang')
        ON CONFLICT (id) DO NOTHING
    """)

    cur.execute("""
        INSERT INTO users VALUES (2, 'Nguyen Van A')
        ON CONFLICT (id) DO NOTHING
    """)

    cur.execute("""
        INSERT INTO users VALUES (3, 'Tran Van B')
        ON CONFLICT (id) DO NOTHING
    """)

    conn.commit()

    cur.execute("SELECT * FROM users")
    users = cur.fetchall()
    conn.close()

    html = "<h1>Danh sach Users 1111</h1>"
    for user in users:
        html += f"<p>{user[0]} - {user[1]}</p>"

    return html

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)
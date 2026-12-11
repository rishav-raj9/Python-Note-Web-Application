from flask import Flask, render_template, request, redirect
import sqlite3
from datetime import datetime

app = Flask(__name__)

def init_db():
    conn = sqlite3.connect("memories.db")
    cursor = conn.cursor()

    cursor.execute("""
    CREATE TABLE IF NOT EXISTS memories (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        title TEXT NOT NULL,
        category TEXT NOT NULL,
        content TEXT NOT NULL,
        created_at TEXT NOT NULL
    )
    """)

    conn.commit()
    conn.close()

init_db()


@app.route("/")
def index():

    search_query = request.args.get("search", "")

    conn = sqlite3.connect("memories.db")
    cursor = conn.cursor()

    if search_query:
        cursor.execute("""
        SELECT * FROM memories
        WHERE title LIKE ? OR content LIKE ?
        ORDER BY id DESC
        """,
        (
            f"%{search_query}%",
            f"%{search_query}%"
        ))
    else:
        cursor.execute("""
        SELECT * FROM memories
        ORDER BY id DESC
        """)

    memories = cursor.fetchall()

    conn.close()

    return render_template(
        "index.html",
        memories=memories,
        search_query=search_query
    )


@app.route("/add", methods=["POST"])
def add_memory():

    title = request.form["title"]

    category = request.form["category"]

    content = request.form["content"]

    conn = sqlite3.connect("memories.db")
    cursor = conn.cursor()

    cursor.execute("""
    INSERT INTO memories
    (title, category, content, created_at)

    VALUES (?, ?, ?, ?)
    """,
    (
        title,
        category,
        content,
        datetime.now().strftime(
            "%d-%b-%Y %I:%M %p"
        )
    ))

    conn.commit()
    conn.close()

    return redirect("/")


@app.route("/delete/<int:id>")
def delete_memory(id):

    conn = sqlite3.connect("memories.db")
    cursor = conn.cursor()

    cursor.execute(
        "DELETE FROM memories WHERE id = ?",
        (id,)
    )

    conn.commit()
    conn.close()

    return redirect("/")


if __name__ == "__main__":
    app.run(debug=True)
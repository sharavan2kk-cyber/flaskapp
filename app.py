import os
import sqlite3
from functools import wraps
from flask import Flask, render_template, request, redirect, url_for, session, flash, jsonify, send_from_directory
from werkzeug.security import generate_password_hash, check_password_hash

app = Flask(__name__)
app.secret_key = os.environ.get("SECRET_KEY", "change-this-to-a-random-secret-key-2026")
DB_PATH = "app_data.db"

def get_db():
    conn = sqlite3.connect(DB_PATH)
    conn.row_factory = sqlite3.Row
    return conn

def init_db():
    with get_db() as conn:
        conn.execute('''
            CREATE TABLE IF NOT EXISTS users (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                username TEXT UNIQUE NOT NULL,
                password_hash TEXT NOT NULL,
                created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
            )
        ''')
        conn.execute('''
            CREATE TABLE IF NOT EXISTS tasks (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                user_id INTEGER NOT NULL,
                title TEXT NOT NULL,
                status TEXT DEFAULT 'Pending',
                created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
                FOREIGN KEY (user_id) REFERENCES users (id)
            )
        ''')

init_db()

def login_required(f):
    @wraps(f)
    def decorated(*args, **kwargs):
        if "user_id" not in session:
            return redirect(url_for("login"))
        return f(*args, **kwargs)
    return decorated

@app.route("/register", methods=["GET", "POST"])
def register():
    if request.method == "POST":
        username = request.form.get("username", "").strip()
        password = request.form.get("password", "").strip()
        if not username or not password:
            flash("Username and password are required.")
            return redirect(url_for("register"))
        try:
            with get_db() as conn:
                conn.execute(
                    "INSERT INTO users (username, password_hash) VALUES (?, ?)",
                    (username, generate_password_hash(password))
                )
            flash("Account created! Please log in.")
            return redirect(url_for("login"))
        except sqlite3.IntegrityError:
            flash("Username already exists. Pick another one.")
            return redirect(url_for("register"))
    return render_template("auth.html", mode="register")

@app.route("/login", methods=["GET", "POST"])
def login():
    if request.method == "POST":
        username = request.form.get("username", "").strip()
        password = request.form.get("password", "").strip()
        with get_db() as conn:
            user = conn.execute("SELECT * FROM users WHERE username = ?", (username,)).fetchone()
        if user and check_password_hash(user["password_hash"], password):
            session["user_id"] = user["id"]
            session["username"] = user["username"]
            return redirect(url_for("home"))
        flash("Invalid username or password.")
        return redirect(url_for("login"))
    return render_template("auth.html", mode="login")

@app.route("/logout")
def logout():
    session.clear()
    return redirect(url_for("login"))

@app.route("/", methods=["GET", "POST"])
@login_required
def home():
    user_id = session["user_id"]
    if request.method == "POST":
        title = request.form.get("title", "").strip()
        if title:
            with get_db() as conn:
                conn.execute("INSERT INTO tasks (user_id, title) VALUES (?, ?)", (user_id, title))
        return redirect(url_for("home"))
    with get_db() as conn:
        tasks = conn.execute("SELECT * FROM tasks WHERE user_id = ? ORDER BY id DESC", (user_id,)).fetchall()
    return render_template("index.html", tasks=tasks, username=session.get("username"))

@app.route("/toggle/<int:task_id>", methods=["POST"])
@login_required
def toggle_task(task_id):
    user_id = session["user_id"]
    with get_db() as conn:
        task = conn.execute("SELECT status FROM tasks WHERE id = ? AND user_id = ?", (task_id, user_id)).fetchone()
        if task:
            new_status = "Completed" if task["status"] == "Pending" else "Pending"
            conn.execute("UPDATE tasks SET status = ? WHERE id = ? AND user_id = ?", (new_status, task_id, user_id))
    return redirect(url_for("home"))

@app.route("/delete/<int:task_id>", methods=["POST"])
@login_required
def delete_task(task_id):
    user_id = session["user_id"]
    with get_db() as conn:
        conn.execute("DELETE FROM tasks WHERE id = ? AND user_id = ?", (task_id, user_id))
    return redirect(url_for("home"))

@app.route("/api/tasks", methods=["GET"])
@login_required
def api_get_tasks():
    user_id = session["user_id"]
    with get_db() as conn:
        rows = conn.execute("SELECT id, title, status, created_at FROM tasks WHERE user_id = ? ORDER BY id DESC", (user_id,)).fetchall()
    return jsonify([dict(row) for row in rows])

@app.route("/api/tasks", methods=["POST"])
@login_required
def api_create_task():
    user_id = session["user_id"]
    data = request.get_json(silent=True) or {}
    title = data.get("title", "").strip()
    if not title:
        return jsonify({"error": "Title is required"}), 400
    with get_db() as conn:
        cur = conn.execute("INSERT INTO tasks (user_id, title) VALUES (?, ?)", (user_id, title))
        task_id = cur.lastrowid
    return jsonify({"id": task_id, "title": title, "status": "Pending"}), 201

@app.route("/privacy")
def privacy():
    return "<h1>Privacy Policy</h1><p>This app respects user privacy and does not sell personal data.</p>"

@app.route("/.well-known/assetlinks.json")
def assetlinks():
    return send_from_directory("static/.well-known", "assetlinks.json")

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=8000)

import sqlite3
from flask import Flask, render_template, request, redirect

app = Flask(__name__)

# Database Connection
conn = sqlite3.connect("network.db", check_same_thread=False)
cursor = conn.cursor()

# Create Table
cursor.execute("""
CREATE TABLE IF NOT EXISTS users (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    name TEXT,
    email TEXT,
    skills TEXT,
    interests TEXT
)
""")
conn.commit()

# Home Page
@app.route("/")
def home():
    return render_template("index.html")

# Register Page
@app.route("/register", methods=["GET", "POST"])
def register():
    if request.method == "POST":
        name = request.form["name"]
        email = request.form["email"]
        skills = request.form["skills"]
        interests = request.form["interests"]

        cursor.execute(
            "INSERT INTO users (name, email, skills, interests) VALUES (?, ?, ?, ?)",
            (name, email, skills, interests)
        )
        conn.commit()

        return redirect("/dashboard")

    return render_template("register.html")

# Dashboard Page
@app.route("/dashboard")
def dashboard():
    cursor.execute("SELECT * FROM users")
    users = cursor.fetchall()
    return render_template("dashboard.html", users=users)

if __name__ == "__main__":
    app.run(debug=True)
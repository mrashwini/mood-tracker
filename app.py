from flask import Flask, render_template, request, redirect
from datetime import date
import sqlite3

app = Flask(__name__)

DB_NAME = "moods.db"

# Create DB table if not exists
def init_db():
    conn = sqlite3.connect(DB_NAME)
    c = conn.cursor()
    c.execute("""
        CREATE TABLE IF NOT EXISTS moods (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            date TEXT UNIQUE,
            mood TEXT
        )
    """)
    conn.commit()
    conn.close()

init_db()

@app.route('/')
def home():
    conn = sqlite3.connect(DB_NAME)
    c = conn.cursor()
    c.execute("SELECT mood FROM moods WHERE date = ?", (str(date.today()),))
    today_mood = c.fetchone()
    conn.close()
    return render_template("index.html", mood=today_mood[0] if today_mood else "Not logged yet")

@app.route('/log', methods=['GET', 'POST'])
def log_mood():
    if request.method == 'POST':
        mood = request.form['mood']
        conn = sqlite3.connect(DB_NAME)
        c = conn.cursor()
        try:
            c.execute("INSERT INTO moods (date, mood) VALUES (?, ?)", (str(date.today()), mood))
            conn.commit()
        except sqlite3.IntegrityError:
            pass  # Already logged today
        conn.close()
        return redirect('/')
    return render_template("log.html")

@app.route('/history')
def history():
    conn = sqlite3.connect(DB_NAME)
    c = conn.cursor()
    c.execute("SELECT date, mood FROM moods ORDER BY date DESC")
    moods = c.fetchall()
    conn.close()
    return render_template("history.html", moods=moods)

if __name__ == "__main__":
    app.run(host='0.0.0.0', port=5000)

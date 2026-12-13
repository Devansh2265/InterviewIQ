from flask import Flask, render_template, request, redirect, url_for, session, flash
import sqlite3, os, random, re
from datetime import datetime
from evaluator import evaluate_answer
from questions import QUESTION_BANK

BASE_DIR = os.path.dirname(os.path.abspath(__file__))
app = Flask(__name__)
app.secret_key = os.environ.get("SECRET_KEY", "change-this-secret-before-deployment")
DB_PATH = os.path.join(BASE_DIR, "interviewiq.db")

def db():
    conn = sqlite3.connect(DB_PATH)
    conn.row_factory = sqlite3.Row
    return conn

def init_db():
    with db() as conn:
        conn.execute("""
            CREATE TABLE IF NOT EXISTS attempts (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                role TEXT NOT NULL,
                topic TEXT NOT NULL,
                difficulty TEXT NOT NULL,
                question TEXT NOT NULL,
                answer TEXT NOT NULL,
                score INTEGER NOT NULL,
                feedback TEXT NOT NULL,
                created_at TEXT NOT NULL
            )
        """)

@app.route("/")
def home():
    with db() as conn:
        total = conn.execute("SELECT COUNT(*) FROM attempts").fetchone()[0]
        avg = conn.execute("SELECT ROUND(AVG(score), 1) FROM attempts").fetchone()[0] or 0
        recent = conn.execute("SELECT * FROM attempts ORDER BY id DESC LIMIT 5").fetchall()
    return render_template("index.html", total=total, avg=avg, recent=recent)

@app.route("/interview", methods=["GET", "POST"])
def interview():
    roles = sorted(QUESTION_BANK.keys())
    if request.method == "POST":
        role = request.form.get("role", roles[0])
        topic = request.form.get("topic", "Mixed")
        difficulty = request.form.get("difficulty", "Intermediate")
        pool = [q for q in QUESTION_BANK.get(role, []) if topic == "Mixed" or q["topic"] == topic]
        if not pool:
            pool = QUESTION_BANK.get(role, QUESTION_BANK[roles[0]])
        q = random.choice(pool)
        session["current_question"] = q
        session["role"] = role
        session["difficulty"] = difficulty
        return redirect(url_for("answer"))
    return render_template("setup.html", roles=roles)

@app.route("/answer")
def answer():
    q = session.get("current_question")
    if not q:
        return redirect(url_for("interview"))
    return render_template("answer.html", question=q, role=session.get("role"), difficulty=session.get("difficulty"))

@app.route("/evaluate", methods=["POST"])
def evaluate():
    q = session.get("current_question")
    if not q:
        flash("Your interview session expired. Please start again.", "warning")
        return redirect(url_for("interview"))
    answer_text = request.form.get("answer", "").strip()
    if len(answer_text) < 15:
        flash("Please write a more complete answer (at least 15 characters).", "warning")
        return redirect(url_for("answer"))
    result = evaluate_answer(answer_text, q["keywords"], q["ideal_points"])
    role = session.get("role", "General")
    difficulty = session.get("difficulty", "Intermediate")
    with db() as conn:
        cur = conn.execute("""
            INSERT INTO attempts (role, topic, difficulty, question, answer, score, feedback, created_at)
            VALUES (?, ?, ?, ?, ?, ?, ?, ?)
        """, (role, q["topic"], difficulty, q["question"], answer_text,
              result["score"], " | ".join(result["feedback"]), datetime.now().isoformat(timespec="minutes")))
        attempt_id = cur.lastrowid
    session.pop("current_question", None)
    return redirect(url_for("result", attempt_id=attempt_id))

@app.route("/result/<int:attempt_id>")
def result(attempt_id):
    with db() as conn:
        attempt = conn.execute("SELECT * FROM attempts WHERE id = ?", (attempt_id,)).fetchone()
    if not attempt:
        return redirect(url_for("home"))
    q = next((x for items in QUESTION_BANK.values() for x in items if x["question"] == attempt["question"]), None)
    result_data = evaluate_answer(attempt["answer"], q["keywords"], q["ideal_points"]) if q else {
        "score": attempt["score"], "matched": [], "missing": [], "feedback": attempt["feedback"].split(" | ")
    }
    return render_template("result.html", attempt=attempt, result=result_data)

@app.route("/history")
def history():
    with db() as conn:
        attempts = conn.execute("SELECT * FROM attempts ORDER BY id DESC").fetchall()
        stats = conn.execute("SELECT COUNT(*) total, ROUND(AVG(score),1) avg FROM attempts").fetchone()
    return render_template("history.html", attempts=attempts, stats=stats)

@app.route("/clear-history", methods=["POST"])
def clear_history():
    with db() as conn:
        conn.execute("DELETE FROM attempts")
    flash("Practice history cleared.", "success")
    return redirect(url_for("history"))
init_db()

if __name__ == "__main__":
    app.run(debug=True, host="127.0.0.1", port=5000)
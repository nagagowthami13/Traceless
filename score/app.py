
from flask import Flask, request, jsonify, send_from_directory
import sqlite3
import requests
import ollama
from pathlib import Path
from datetime import date, timedelta

app = Flask(__name__)

FRONTEND = Path(__file__).resolve().parent.parent / "frontend"
DATABASE = Path(__file__).resolve().parent / "traceless.db"


# Database connection
def get_connection():
    return sqlite3.connect(DATABASE)


# Create database tables
def init_db():

    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute("""
        CREATE TABLE IF NOT EXISTS scan_history (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            email TEXT NOT NULL,
            breach_count INTEGER,
            risk_level TEXT,
            exposure_score INTEGER,
            scan_date DATETIME DEFAULT CURRENT_TIMESTAMP
        )
    """)

    cursor.execute("""
        CREATE TABLE IF NOT EXISTS reminders (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            email TEXT NOT NULL,
            reminder_date TEXT,
            message TEXT
        )
    """)

    conn.commit()
    conn.close()

# Save scan and reminder
def save_scan(email, count, risk, score):

    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute("""
        INSERT INTO scan_history
        (email, breach_count, risk_level, exposure_score)
        VALUES (?, ?, ?, ?)
    """, (email, count, risk, score))

    reminder_date = date.today() + timedelta(days=30)

    cursor.execute("""
        INSERT INTO reminders
        (email, reminder_date, message)
        VALUES (?, ?, ?)
    """, (
        email,
        reminder_date.isoformat(),
        "Time to check your digital exposure again!"
    ))

    conn.commit()
    conn.close()


# Calculate exposure score
def calculate_risk(count):

    if count == 0:
        return 0, "Low"
    elif count <= 2:
        return 40, "Moderate"
    elif count <= 5:
        return 70, "High"
    else:
        return 90, "Very High"


# Homepage
@app.route("/")
def home():
    return send_from_directory(FRONTEND, "t.html")


# Frontend files
@app.route("/<path:filename>")
def frontend_files(filename):
    return send_from_directory(FRONTEND, filename)


# Email breach scan
@app.route("/scan", methods=["POST"])
def scan():

    data = request.get_json(silent=True) or {}
    email = data.get("email", "")

    if not isinstance(email, str):
        return jsonify({"error": "Invalid email address"}), 400

    email = email.strip().lower()

    if (
        not email
        or "@" not in email
        or "." not in email.split("@")[-1]
    ):
        return jsonify({
            "error": "Enter a valid email address"
        }), 400

    url = "https://api.xposedornot.com/v1/check-email/"

    try:

        response = requests.get(
            url + requests.utils.quote(email, safe=""),
            timeout=15
        )

        if response.status_code == 404:
            breaches = []

        elif response.status_code == 200:

            result = response.json()
            raw_breaches = result.get("breaches", [])

            if isinstance(raw_breaches, dict):
                raw_breaches = raw_breaches.get("breaches", [])

            breaches = []

            if isinstance(raw_breaches, list):

                for group in raw_breaches:

                    if isinstance(group, list):
                        breaches.extend(group)

                    elif isinstance(group, str):
                        breaches.append(group)

            elif isinstance(raw_breaches, str):
                breaches.append(raw_breaches)

            else:
                return jsonify({
                    "error": "Unexpected breach API response."
                }), 502

        else:
            return jsonify({
                "error": "Breach service unavailable. Please try later."
            }), 502

    except requests.Timeout:
        return jsonify({
            "error": "Breach service took too long to respond."
        }), 504

    except requests.RequestException:
        return jsonify({
            "error": "Unable to connect to breach checking service."
        }), 503

    except (ValueError, TypeError):
        return jsonify({
            "error": "Invalid response from breach checking service."
        }), 502

    # Remove duplicate breach names
    breaches = list(dict.fromkeys(breaches))

    count = len(breaches)

    # Calculate score and risk
    score, risk = calculate_risk(count)

    # Security recommendations
    if count == 0:

        suggestions = [
            "Keep using unique passwords for every account.",
            "Enable two-factor authentication.",
            "Check your email for suspicious activity."
        ]

    else:

        suggestions = [
            "Change passwords on affected services.",
            "Enable two-factor authentication.",
            "Watch for suspicious login activity.",
            "Avoid clicking suspicious email links."
        ]

    # Save scan and reminder
    try:
        save_scan(email, count, risk, score)

    except sqlite3.Error:
        app.logger.exception("Database save failed")

        return jsonify({
            "error": "Could not save scan results to database."
        }), 500

    return jsonify({
        "email": email,
        "breach_count": count,
        "breaches": breaches,
        "score": score,
        "risk": risk,
        "suggestions": suggestions,
        "message": "Results are based on available breach records. No matches do not guarantee that an email has never been exposed."
    })


# Display reminders
@app.route("/reminders")
def get_reminders():

    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute("""
        SELECT email, reminder_date, message
        FROM reminders
        ORDER BY id DESC
        LIMIT 5
    """)

    rows = cursor.fetchall()
    conn.close()

    reminders = []

    for row in rows:
        reminders.append({
            "email": row[0],
            "date": row[1],
            "message": row[2]
        })

    return jsonify(reminders)


# Display scan history
@app.route("/history")
def get_history():

    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute("""
        SELECT email, breach_count, risk_level,
               exposure_score, scan_date
        FROM scan_history
        ORDER BY id DESC
        LIMIT 10
    """)

    rows = cursor.fetchall()
    conn.close()

    history = []

    for row in rows:
        history.append({
            "email": row[0],
            "breaches": row[1],
            "risk": row[2],
            "score": row[3],
            "date": row[4]
        })

    return jsonify(history)


# Ollama AI explanation
@app.route("/ai-explain", methods=["POST"])
def ai_explain():

    data = request.get_json(silent=True) or {}

    score = data.get("score")
    risk = data.get("risk")
    exposure = data.get("exposure")

    prompt = f"""
    You are the TraceLess AI Security Assistant.

    Explain this security result in simple words.

    Digital Exposure Score: {score}/100
    Risk Level: {risk}
    Exposure Information: {exposure}

    Give:
    - 3 short bullet points
    - Simple English
    - Under 60 words

    Do not invent breach information.
    """

    try:

        response = ollama.chat(
            model="llama3.2:3b",
            messages=[
                {"role": "user", "content": prompt}
            ]
        )

        return jsonify({
            "explanation": response["message"]["content"]
        })

    except Exception:

        app.logger.exception("Ollama request failed")

        return jsonify({
            "error": "AI assistant is currently unavailable."
        }), 503


init_db()

if __name__ == "__main__":
    app.run(debug=True)

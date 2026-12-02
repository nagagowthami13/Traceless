
import sqlite3

conn = sqlite3.connect("traceless.db")
cursor = conn.cursor()

cursor.execute("""
CREATE TABLE IF NOT EXISTS scan_history (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    email TEXT NOT NULL,
    breach_count INTEGER,
    risk_level TEXT,
    exposure_score INTEGER,
    scan_date TIMESTAMP DEFAULT CURRENT_TIMESTAMP
)
""")

cursor.execute("""
CREATE TABLE IF NOT EXISTS reminders (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    email TEXT NOT NULL,
    reminder_date TEXT NOT NULL,
    message TEXT,
    completed INTEGER DEFAULT 0
)
""")

conn.commit()
conn.close()

print("TraceLess database ready! 💜")

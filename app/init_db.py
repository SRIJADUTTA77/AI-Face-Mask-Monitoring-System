import sqlite3
import os

db_path = os.path.join(os.path.dirname(__file__), "violations.db")

conn = sqlite3.connect(db_path)
cursor = conn.cursor()

cursor.execute("""
CREATE TABLE IF NOT EXISTS violations (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    filename TEXT,
    label TEXT,
    confidence REAL,
    timestamp TEXT
)
""")

conn.commit()
conn.close()

print("Database initialized successfully.")
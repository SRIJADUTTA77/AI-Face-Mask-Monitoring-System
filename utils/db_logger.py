import sqlite3
import os
from config import SNAPSHOT_DIR

DB_PATH = os.path.join(SNAPSHOT_DIR, "violations.db")


def init_db():
    conn = sqlite3.connect(DB_PATH)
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


def log_violation(filename, label, confidence, timestamp):

    conn = sqlite3.connect(DB_PATH)
    cursor = conn.cursor()

    cursor.execute("""
        INSERT INTO violations (filename, label, confidence, timestamp)
        VALUES (?, ?, ?, ?)
    """, (filename, label, confidence, timestamp))

    conn.commit()
    conn.close()
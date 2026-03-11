import os
import csv
import sys
from flask import Flask, render_template, send_from_directory, send_file
from datetime import datetime
import sqlite3

ROOT_DIR = os.path.abspath(os.path.join(os.path.dirname(__file__), ".."))
if ROOT_DIR not in sys.path:
    sys.path.insert(0, ROOT_DIR)

# Import paths from config
from config import SNAPSHOT_DIR, LOG_PATH, TEMPLATE_FOLDER

app = Flask(__name__, template_folder=TEMPLATE_FOLDER)

from utils.db_logger import DB_PATH

def load_snapshot_log():

    conn = sqlite3.connect(DB_PATH)
    cursor = conn.cursor()

    cursor.execute("""
        SELECT filename, label, confidence, timestamp
        FROM violations
        ORDER BY timestamp DESC
    """)

    rows = cursor.fetchall()

    conn.close()

    logs = []

    for r in rows:
        logs.append({
            "filename": r[0],
            "label": r[1],
            "confidence": r[2],
            "timestamp": r[3]
        })

    return logs

@app.route("/")
def index():
    entries = load_snapshot_log()
    return render_template("audit_view.html", entries=entries)

@app.route("/snapshots/<filename>")
def serve_image(filename):
    return send_from_directory(SNAPSHOT_DIR, filename)
@app.route("/download_log")
def download_log():
    return send_file(LOG_PATH, as_attachment=True)

if __name__ == "__main__":
    app.run(debug=True, port=5000)
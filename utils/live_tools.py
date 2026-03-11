# utils/live_tools.py

import cv2
import os
import time
import csv

# 📁 Snapshot directory (autocreate)
from config import SNAPSHOT_DIR, LOG_PATH

os.makedirs(SNAPSHOT_DIR, exist_ok=True)
last_capture_time = 0
CAPTURE_COOLDOWN = 5   # seconds
# 🎨 Overlay prediction and scores
def overlay_prediction(frame, x, y, w, h, label, mask_score, no_mask_score):
    color = (0, 255, 0) if label == "MASK" else (0, 0, 255) if label == "NO MASK" else (255, 255, 0)
    cv2.rectangle(frame, (x, y), (x+w, y+h), color, 2)
    cv2.putText(frame, f"{label}", (x, y-10), cv2.FONT_HERSHEY_SIMPLEX, 0.7, color, 2)
    cv2.putText(frame, f"Mask: {mask_score:.2f} | NoMask: {no_mask_score:.2f}",
                (x, y+h+20), cv2.FONT_HERSHEY_SIMPLEX, 0.5, color, 1)

# 💾 Save snapshot & log to CSV
import os
import csv
import time
import cv2

from config import SNAPSHOT_DIR, LOG_PATH

from utils.db_logger import log_violation, init_db

init_db()

def save_snapshot(frame, label, confidence):

    global last_capture_time

    if label != "NO MASK" or confidence < 0.85:
        return

    current_time = time.time()

    if current_time - last_capture_time < CAPTURE_COOLDOWN:
        return

    last_capture_time = current_time

    timestamp = time.strftime("%Y%m%d_%H%M%S")

    filename = f"violation_{timestamp}.jpg"

    filepath = os.path.join(SNAPSHOT_DIR, filename)

    cv2.imwrite(filepath, frame)

    print(f"[INFO] Snapshot saved: {filename}")

    log_violation(filename, label, confidence, timestamp)
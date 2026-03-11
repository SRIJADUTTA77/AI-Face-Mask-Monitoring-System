import sys
import os
import cv2
import time
import numpy as np
import threading
import sqlite3

from flask import Flask, render_template, Response, redirect, jsonify, send_from_directory

from tensorflow.keras.models import load_model
from tensorflow.keras.preprocessing.image import img_to_array
from ultralytics import YOLO
from deep_sort_realtime.deepsort_tracker import DeepSort

# ------------------------------------------------
# Project paths
# ------------------------------------------------
ROOT_DIR = os.path.abspath(os.path.join(os.path.dirname(__file__), ".."))
sys.path.append(ROOT_DIR)

BASE_DIR = os.path.dirname(os.path.abspath(__file__))
DB_PATH = os.path.join(BASE_DIR, "violations.db")

from utils.live_tools import overlay_prediction, save_snapshot
from utils.alerts import alert

# ------------------------------------------------
# Flask
# ------------------------------------------------
app = Flask(__name__, template_folder="../web/templates")

# ------------------------------------------------
# Database Initialization
# ------------------------------------------------
def init_database():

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

# Run once
init_database()

# ------------------------------------------------
# Camera
# ------------------------------------------------
camera = cv2.VideoCapture(0, cv2.CAP_DSHOW)

camera.set(cv2.CAP_PROP_FRAME_WIDTH, 640)
camera.set(cv2.CAP_PROP_FRAME_HEIGHT, 480)

# ------------------------------------------------
# Models
# ------------------------------------------------
mask_model = load_model(os.path.join(ROOT_DIR, "models", "mobilenet_model.h5"))
yolo_model = YOLO(os.path.join(ROOT_DIR, "models", "yolov8n-face.pt"))

tracker = DeepSort(max_age=30)

# ------------------------------------------------
# Shared frame
# ------------------------------------------------
frame_lock = threading.Lock()
current_frame = None

alerted_ids = set()
system_started = False


# ------------------------------------------------
# Face preprocessing
# ------------------------------------------------
def preprocess_face(face):

    face = cv2.resize(face, (128,128))
    face = face.astype("float")/255.0
    face = img_to_array(face)
    face = np.expand_dims(face,axis=0)

    return face


# ------------------------------------------------
# Detection Thread
# ------------------------------------------------
def detection_loop():

    global current_frame

    while True:

        success, frame = camera.read()

        if not success:
            continue

        results = yolo_model(frame, conf=0.4)

        detections = []

        for r in results:

            if r.boxes is None:
                continue

            for box in r.boxes:

                x1,y1,x2,y2 = map(int,box.xyxy[0])
                w = x2-x1
                h = y2-y1

                detections.append(([x1,y1,w,h],1.0,"face"))

        tracks = tracker.update_tracks(detections, frame=frame)

        face_count = 0

        for track in tracks:

            if not track.is_confirmed():
                continue

            track_id = track.track_id
            l,t,r,b = map(int,track.to_ltrb())

            face = frame[t:b,l:r]

            if face.size == 0:
                continue

            face_count += 1

            face = preprocess_face(face)

            pred = mask_model.predict(face, verbose=0)[0]

            mask_score = float(pred[0])
            no_mask_score = float(pred[1])

            label = "MASK" if mask_score > no_mask_score else "NO MASK"

            overlay_prediction(frame,l,t,r-l,b-t,label,mask_score,no_mask_score)

            if label == "NO MASK":

                if track_id not in alerted_ids:

                    alert("NO MASK")
                    save_snapshot(frame,label,no_mask_score)

                    alerted_ids.add(track_id)

        cv2.putText(frame,f"Faces Detected: {face_count}",
                    (10,25),cv2.FONT_HERSHEY_SIMPLEX,0.7,(0,255,255),2)

        timestamp = time.strftime("%Y-%m-%d %H:%M:%S")

        cv2.putText(frame,timestamp,
                    (10,50),cv2.FONT_HERSHEY_SIMPLEX,0.6,(200,200,200),1)

        with frame_lock:
            current_frame = frame.copy()


# ------------------------------------------------
# Video streaming
# ------------------------------------------------
def generate_frames():

    global system_started

    if not system_started:

        detection_thread = threading.Thread(target=detection_loop, daemon=True)
        detection_thread.start()

        system_started = True

        print("Camera detection started")

    while True:

        with frame_lock:
            frame = None if current_frame is None else current_frame.copy()

        if frame is None:
            time.sleep(0.01)
            continue

        ret, buffer = cv2.imencode('.jpg', frame)
        frame = buffer.tobytes()

        yield (b'--frame\r\n'
               b'Content-Type: image/jpeg\r\n\r\n' + frame + b'\r\n')


# ------------------------------------------------
# ROUTES
# ------------------------------------------------
@app.route('/')
def index():
    return render_template("index.html")


@app.route('/video_feed')
def video_feed():

    return Response(generate_frames(),
                    mimetype='multipart/x-mixed-replace; boundary=frame')


# ------------------------------------------------
# Audit Viewer
# ------------------------------------------------
@app.route('/audit')
def audit():

    conn = sqlite3.connect(DB_PATH)
    cursor = conn.cursor()

    cursor.execute("""
    SELECT filename,label,confidence,timestamp
    FROM violations
    ORDER BY id DESC
    """)

    rows = cursor.fetchall()
    conn.close()

    snapshot_dir = os.path.join(ROOT_DIR, "web", "snapshots")

    entries = []

    for r in rows:

        filepath = os.path.join(snapshot_dir, r[0])

        if os.path.exists(filepath):

            entries.append({
                "filename": r[0],
                "label": r[1],
                "confidence": r[2],
                "timestamp": r[3]
            })

    return render_template("audit_view.html", entries=entries)




# ------------------------------------------------
# Serve snapshots
# ------------------------------------------------
@app.route('/snapshots/<filename>')
def serve_snapshot(filename):

    snapshot_dir = os.path.join(ROOT_DIR, "web", "snapshots")

    return send_from_directory(snapshot_dir, filename)


# ------------------------------------------------
# Statistics API
# ------------------------------------------------
@app.route('/stats')
def stats():

    conn = sqlite3.connect(DB_PATH)
    cursor = conn.cursor()

    cursor.execute("SELECT COUNT(*) FROM violations")

    total = cursor.fetchone()[0]

    conn.close()

    return jsonify({
        "total_violations": total,
        "system": "ACTIVE"
    })

# ------------------------------------------------
# Clean Database
# ------------------------------------------------
@app.route('/clean_db', methods=['GET','POST'])
def clean_db():

    conn = sqlite3.connect(DB_PATH)
    cursor = conn.cursor()

    cursor.execute("DELETE FROM violations")

    conn.commit()
    conn.close()

    # remove snapshots
    snapshot_dir = os.path.join(ROOT_DIR,"web","snapshots")

    for f in os.listdir(snapshot_dir):
        if f.startswith("violation_"):
            os.remove(os.path.join(snapshot_dir,f))

    print("Database and snapshots cleaned")

    return redirect("/audit")

# ------------------------------------------------
# MAIN
# ------------------------------------------------
if __name__ == "__main__":

    print("AI Mask Monitoring System Started")

    app.run(
        host="0.0.0.0",
        port=5000,
        debug=False,
        use_reloader=False
    )
import signal

def shutdown_handler(sig, frame):
    print("Shutting down camera...")
    camera.release()
    sys.exit(0)

signal.signal(signal.SIGINT, shutdown_handler)
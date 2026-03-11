from ultralytics import YOLO
import cv2

# Load YOLOv8 model
model = YOLO("yolov8n.pt")


def detect_faces(frame):

    results = model(frame)

    detections = []

    for r in results:
        for box in r.boxes:

            x1, y1, x2, y2 = map(int, box.xyxy[0])
            conf = float(box.conf[0])

            detections.append((x1, y1, x2-x1, y2-y1, conf))

    return detections
# AI Face Mask Monitoring System

A real-time AI surveillance system that detects whether people are wearing face masks using computer vision and deep learning.

This system uses **YOLOv8 for face detection**, **DeepSORT for tracking**, and a **MobileNet CNN classifier for mask detection**. When a violation is detected, the system triggers an alert, captures a snapshot, logs the event into a SQLite database, and displays the results through a Flask web dashboard.

---

# Features

• Real-time webcam monitoring  
• YOLOv8 face detection  
• DeepSORT object tracking  
• MobileNet CNN mask classifier  
• Audio alert for **NO MASK** detection  
• Automatic violation snapshot capture  
• SQLite database logging  
• Flask live video dashboard  
• Snapshot audit viewer  
• Clean database option  

---

# System Architecture


Camera
↓
YOLOv8 Face Detection
↓
DeepSORT Tracking
↓
Mask Classification (MobileNet CNN)
↓
Violation Detection
↓
Alert + Snapshot Capture
↓
SQLite Database
↓
Flask Dashboard


---

# Project Structure


AI-Face-Mask-Monitoring-System
│
├── app
│   ├── app.py
│   ├── audit_viewer.py
│   ├── clean_db.py
│   ├── init_db.py
│   │
│   └── database
│        └── violations.db
│
├── detection
│   ├── mask_detector.py
│   └── yolo_detector.py
│
├── models
│   ├── mobilenet_model.h5
│   └── yolov8n-face.pt
│
├── utils
│   ├── alerts.py
│   ├── db_logger.py
│   ├── live_tools.py
│   ├── overlay.py
│   └── haarcascade_frontalface_default.xml
│
├── web
│   ├── templates
│   │   ├── index.html
│   │   └── audit_view.html
│   │
│   └── snapshots
│        └── violation_20260310_230108.jpg
│
├── training
│   ├── data_preparation.py
│   ├── mobilenet_train.py
│   ├── train_model.py
│   └── prepare_validation_set.py
│
├── docs
│   ├── face_mask_project_report.pdf
│   ├── model_layer_plot.png
│   └── proj_flowchart.png
│
├── logs
├── data_sample
│
├── config.py
├── requirements.txt
├── README.md
└── .gitignore

---

# Installation

### 1 Create Virtual Environment


python -m venv ai_env


Activate:


ai_env\Scripts\activate


---

### 2 Install Dependencies


pip install -r requirements.txt


---

# Run the System


python app/app.py


Open browser:


http://127.0.0.1:5000


---

# Dashboard Features

### Live Camera Monitoring

• Green Box → Mask detected  
• Red Box → No mask detected  

### Violation Detection

When a violation occurs:

• Voice alert is triggered  
• Snapshot is captured  
• Record stored in SQLite database  

---

# Snapshot Audit Viewer

The audit dashboard shows:

• Violation image  
• Detection confidence  
• Timestamp  

You can also:

• Clean the database  
• Remove snapshot records  

---

# Example Output

Mask detected:


[MASK]


No mask detected:


[NO MASK]


System generates:

• Alert sound  
• Snapshot image  
• Database log  

---

# Technologies Used

• Python  
• OpenCV  
• TensorFlow / Keras  
• YOLOv8  
• DeepSORT  
• Flask  
• SQLite  

---

# Future Enhancements

• Multi-camera monitoring  
• Cloud deployment (Google Cloud Run)  
• Violation analytics dashboard  
• Email / Telegram alerts  
• GPU acceleration  
• Docker containerization  

---

# Author

**Srija Dutta**  
AI & ML Internship Project  
Elevate Labs – Jan 2026  
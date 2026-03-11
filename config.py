import os

BASE_DIR = os.path.dirname(os.path.abspath(__file__))

# Models
MODEL_PATH = os.path.join(BASE_DIR, "models", "mobilenet_model.h5")

# Haar cascade
CASCADE_PATH = os.path.join(BASE_DIR, "utils", "haarcascade_frontalface_default.xml")

# Web folders
TEMPLATE_FOLDER = os.path.join(BASE_DIR, "web", "templates")
SNAPSHOT_DIR = os.path.join(BASE_DIR, "web", "snapshots")

# Log file
LOG_PATH = os.path.join(SNAPSHOT_DIR, "log.csv")
import pyttsx3
import threading
import time

engine = pyttsx3.init()
last_label_spoken = None
last_alert_time = 0
ALERT_COOLDOWN = 10

def speak(label):

    def run():
        try:
            engine.say(f"{label} detected")
            engine.runAndWait()
        except Exception as e:
            print(f"[X] Voice error: {e}")

    t = threading.Thread(target=run)
    t.daemon = True
    t.start()

def alert(label):

    global last_label_spoken

    label = label.strip().upper()

    # Speak only for NO MASK
    if label == "NO MASK" and label != last_label_spoken:

        speak(label)

        last_label_spoken = label
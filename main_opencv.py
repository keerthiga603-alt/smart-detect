import cv2
import json
import numpy as np
from ultralytics import YOLO
import os
os.environ["KMP_DUPLICATE_LIB_OK"] = "TRUE"
# ================= LOAD DATA =================
with open("gallery.json", "r") as f:
    gallery = json.load(f)

face_cascade = cv2.CascadeClassifier("haarcascade_frontalface_default.xml")

# Load YOLO model
yolo = YOLO("yolov8n.pt")

# ================= FACE MATCH FUNCTION =================
def match_face(face_img):
    face_img = cv2.resize(face_img, (200, 200))

    best_match = None
    best_score = float("inf")

    for person in gallery:
        stored_face = np.array(person["face"], dtype=np.uint8)
        stored_face = cv2.resize(stored_face, (200, 200))

        diff = np.linalg.norm(stored_face.astype("float") - face_img.astype("float"))

        if diff < best_score:
            best_score = diff
            best_match = person

    # 🔥 stricter threshold to avoid wrong names
    if best_score < 6000:
        return best_match["name"], best_match["status"]
    else:
        return "Unknown", ""

# ================= START CAMERA =================
cap = cv2.VideoCapture(0)

print("🚀 SMART DETECT STARTED (Press Q to exit)")

while True:
    ret, frame = cap.read()

    if not ret:
        continue

    gray = cv2.cvtColor(frame, cv2.COLOR_BGR2GRAY)

    # ================= FACE DETECTION =================
    faces = face_cascade.detectMultiScale(gray, 1.1, 4)

    for (x, y, w, h) in faces:
        face_crop = gray[y:y+h, x:x+w]

        name, status = match_face(face_crop)

        label = name if name == "Unknown" else f"{name} ({status})"

        color = (0, 255, 0) if name == "Unknown" else (0, 0, 255)

        cv2.rectangle(frame, (x, y), (x+w, y+h), color, 2)
        cv2.putText(frame, label, (x, y-10),
                    cv2.FONT_HERSHEY_SIMPLEX, 0.7, color, 2)

    # ================= YOLO OBJECT DETECTION =================
    results = yolo(frame, conf=0.5, verbose=False)

    for r in results:
        for box in r.boxes:
            cls = int(box.cls[0])
            x1, y1, x2, y2 = map(int, box.xyxy[0])

            # 👤 Person
            if cls == 0:
                cv2.rectangle(frame, (x1, y1), (x2, y2), (0, 255, 0), 2)

            # 🚗 Vehicles
            elif cls in [2, 3, 7]:
                cv2.rectangle(frame, (x1, y1), (x2, y2), (255, 0, 0), 2)

    # ================= DISPLAY =================
    cv2.imshow("SMART DETECT", frame)

    if cv2.waitKey(1) & 0xFF == ord('q'):
        break

cap.release()
cv2.destroyAllWindows()
import cv2
import json
import os

GALLERY_FILE = "gallery.json"
CASCADE = cv2.CascadeClassifier("haarcascade_frontalface_default.xml")
def load_gallery():
    if os.path.exists(GALLERY_FILE):
        return json.load(open(GALLERY_FILE))
    return []

def save_gallery(data):
    json.dump(data, open(GALLERY_FILE, "w"), indent=2)

def add_person(image_path, name, status):
    print(f"Processing: {name}")

    img = cv2.imread(image_path)

    if img is None:
        print("❌ Image not found")
        return

    gray = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY)

    faces = CASCADE.detectMultiScale(gray, 1.1, 4)

    if len(faces) == 0:
        print("❌ No face detected")
        return

    x, y, w, h = faces[0]

    face_crop = gray[y:y+h, x:x+w]
    face_crop = cv2.resize(face_crop, (100, 100))

    gallery = load_gallery()

    # avoid duplicates
    for p in gallery:
        if p["name"] == name:
            print("⚠️ Already exists")
            return

    gallery.append({
        "name": name,
        "status": status,
        "face": face_crop.tolist()
    })

    save_gallery(gallery)

    print(f"✅ Added {name}")


# ADD PERSONS
add_person("images/keerthiga_final.jpg", "Keerthiga", "missing")
add_person("images/Dhaarini.jpg", "Dhaarini", "missing")
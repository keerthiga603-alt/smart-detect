import face_recognition
import json
import os
import numpy as np

GALLERY_FILE = "gallery.json"

def load_gallery():
    if os.path.exists(GALLERY_FILE):
        return json.load(open(GALLERY_FILE))
    return []

def save_gallery(data):
    json.dump(data, open(GALLERY_FILE, "w"), indent=2)

def add_person(image_path, name, status):
    print(f"Processing: {name}")

    try:
        # 🔥 SAFE LOAD (best method)
        image = face_recognition.load_image_file(image_path)

        # 🔥 Force correct format
        image = np.asarray(image, dtype=np.uint8)

    except Exception as e:
        print("❌ Image load error:", e)
        return

    try:
        encodings = face_recognition.face_encodings(image)
    except Exception as e:
        print("❌ Encoding error:", e)
        return

    if not encodings:
        print("❌ No face found in image")
        return

    gallery = load_gallery()

    # Avoid duplicate
    for person in gallery:
        if person["name"] == name:
            print(f"⚠️ {name} already exists. Skipping...")
            return

    gallery.append({
        "id": name,
        "name": name,
        "status": status,
        "vector": encodings[0].tolist()
    })

    save_gallery(gallery)

    print(f"✅ Added {name} ({status})")


# 🔥 ADD YOUR PERSONS HERE
add_person("images/keerthiga_final.jpg", "Keerthiga", "missing")
add_person("images/Dhaarini.jpg", "Dhaarini", "missing")
import face_recognition, cv2

img = cv2.imread("images/keerthiga_final.jpg")
if img is None:
    print("❌ Could not read image.")
else:
    img = cv2.cvtColor(img, cv2.COLOR_BGR2RGB)
    print("🧠 dtype:", img.dtype, "| shape:", img.shape)
    encs = face_recognition.face_encodings(img)
    print("✅ Face encodings found:", len(encs))

import cv2

print("🔍 Searching for available cameras...")

for i in range(3):
    cam = cv2.VideoCapture(i, cv2.CAP_DSHOW)
    if cam.isOpened():
        print(f"✅ Camera found at index {i}")
        cam.release()
    else:
        print(f"❌ No camera at index {i}")
        cam.release()

# Now try opening the first working one
index = int(input("Enter the camera index that worked (0/1/2): "))
cam = cv2.VideoCapture(index, cv2.CAP_DSHOW)

if not cam.isOpened():
    print(f"❌ Could not open camera at index {index}")
    exit()

print("✅ Webcam opened successfully!")
while True:
    ret, frame = cam.read()
    if not ret:
        print("⚠️ Frame not captured properly.")
        break

    cv2.imshow("Camera Test - Press Q to Exit", frame)
    if cv2.waitKey(1) & 0xFF == ord('q'):
        break

cam.release()
cv2.destroyAllWindows()

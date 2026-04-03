import cv2

input_path = "images/keerthiga_fixed.jpg"
output_path = "images/keerthiga_clean.jpg"

# Read the image using OpenCV (always 8-bit BGR)
img_bgr = cv2.imread(input_path)

if img_bgr is None:
    print("❌ Could not read image. Check the file path.")
    exit()

# Convert BGR → RGB
img_rgb = cv2.cvtColor(img_bgr, cv2.COLOR_BGR2RGB)

# Save it as a clean JPEG (OpenCV guarantees 8-bit RGB)
cv2.imwrite(output_path, cv2.cvtColor(img_rgb, cv2.COLOR_RGB2BGR))
print(f"✅ Clean 8-bit RGB image saved → {output_path}")

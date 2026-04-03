import cv2

input_path = "images/keerthiga_fixed.jpg"
output_path = "images/keerthiga_clean.jpg"

img = cv2.imread(input_path)

if img is None:
    print("❌ Image not found")
    exit()

# Convert to RGB properly
img_rgb = cv2.cvtColor(img, cv2.COLOR_BGR2RGB)

# Save clean image
cv2.imwrite(output_path, cv2.cvtColor(img_rgb, cv2.COLOR_RGB2BGR))

print("✅ Clean image saved:", output_path)
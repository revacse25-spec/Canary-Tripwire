import cv2
print("Asking macOS for camera permission...")
cam = cv2.VideoCapture(0)
result, image = cam.read()
if result:
    print("✅ Camera is working! Permission granted.")
else:
    print("❌ Camera blocked.")
cam.release()
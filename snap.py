import cv2
import time
import os

# Tell macOS not to panic about background authorization
os.environ['OPENCV_AVFOUNDATION_SKIP_AUTH'] = '1'

def take_photo():
    try:
        cam = cv2.VideoCapture(0, cv2.CAP_AVFOUNDATION)
        if not cam.isOpened():
            cam = cv2.VideoCapture(1, cv2.CAP_AVFOUNDATION) # Fallback for iPhone Continuity
            
        if cam.isOpened():
            # Read a few frames to let the Mac sensor adjust to the light
            for _ in range(10):
                cam.read()
                
            ret, frame = cam.read()
            if ret:
                timestamp = time.strftime("%Y%m%d-%H%M%S")
                filepath = os.path.join(os.path.dirname(os.path.abspath(__file__)), f"attacker_mugshot_{timestamp}.jpg")
                cv2.imwrite(filepath, frame)
                print(f"Photo saved: {filepath}")
        cam.release()
    except Exception as e:
        print(f"Error: {e}")

if __name__ == "__main__":
    take_photo()
import cv2
import time
from playsound import playsound
import random

# Load Haarcascade
face_cascade = cv2.CascadeClassifier(cv2.data.haarcascades + "haarcascade_frontalface_default.xml")

# Open webcam
cap = cv2.VideoCapture(0)

waiting_sound_played = False
capture_done = False

while True:
    ret, frame = cap.read()
    if not ret:
        break

    clean_frame = frame.copy()
    gray = cv2.cvtColor(frame, cv2.COLOR_BGR2GRAY)
    faces = face_cascade.detectMultiScale(gray, 1.2, 5)

    face_count = len(faces)

    # Draw rectangles for all detected faces
    for (x, y, w, h) in faces:
        cv2.rectangle(frame, (x, y), (x + w, y + h), (0, 255, 0), 2)

    # Face count logic
    if face_count in [1, 2]:
        cv2.putText(frame, f"Waiting... ({face_count} face(s) detected)", (30, 50),
                    cv2.FONT_HERSHEY_SIMPLEX, 1, (0, 0, 255), 3)
        if not waiting_sound_played:
            playsound("waiting.mp3") 
            waiting_sound_played = True

    elif face_count >= 3 and not capture_done:
        cv2.putText(frame, "YAAAYYY!!! Capturing...", (30, 50),
                    cv2.FONT_HERSHEY_SIMPLEX, 1, (0, 255, 0), 3)
        playsound("yayy.mp3")  
        filename = f"{random.randint(1000,9999)}.jpg"
        cv2.imwrite(filename, clean_frame)
        print(f"Image saved as {filename}")
        capture_done = True

    else:
        waiting_sound_played = False

    cv2.imshow("Group Selfie Cam", frame)

    if cv2.waitKey(1) & 0xFF == ord('q'):
        print("Exited manually.")
        break

cap.release()
cv2.destroyAllWindows()

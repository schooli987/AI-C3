
import cv2
import time

face_cascade = cv2.CascadeClassifier(cv2.data.haarcascades + "haarcascade_frontalface_default.xml")
cap = cv2.VideoCapture(0)

face_detected = False
start_time = None
countdown_duration = 3

while True:
    ret, frame = cap.read()
    gray = cv2.cvtColor(frame, cv2.COLOR_BGR2GRAY)
    faces = face_cascade.detectMultiScale(gray, 1.2, 5)

    if len(faces) > 0:
        for (x, y, w, h) in faces:
            cv2.rectangle(frame, (x, y), (x + w, y + h), (0, 255, 0), 2)

        if not face_detected:
            face_detected = True
            start_time = time.time()
        else:
            elapsed = time.time() - start_time
            remaining = int(countdown_duration - elapsed + 1)
            if remaining > 0:
                cv2.putText(frame, f"{remaining}", (50, 80),
                            cv2.FONT_HERSHEY_SIMPLEX, 2, (0, 0, 255), 4)
    else:
        face_detected = False
        start_time = None

    cv2.imshow("Face Detection with Timer", frame)

    if cv2.waitKey(1) & 0xFF == ord('q'):
        break

cap.release()
cv2.destroyAllWindows()

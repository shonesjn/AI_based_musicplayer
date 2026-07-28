import cv2
import pyautogui
import time

# Load cascades
face_cascade = cv2.CascadeClassifier(cv2.data.haarcascades + 'haarcascade_frontalface_default.xml')
smile_cascade = cv2.CascadeClassifier(cv2.data.haarcascades + 'haarcascade_smile.xml')

cap = cv2.VideoCapture(0)

is_paused = False
last_action_time = 0

while True:
    ret, frame = cap.read()
    frame = cv2.flip(frame, 1)

    gray = cv2.cvtColor(frame, cv2.COLOR_BGR2GRAY)

    faces = face_cascade.detectMultiScale(gray, 1.3, 5)

    smile_detected = False

    for (x, y, w, h) in faces:
        roi_gray = gray[y:y+h, x:x+w]

        smiles = smile_cascade.detectMultiScale(
            roi_gray,
            scaleFactor=1.5,
            minNeighbors=10,
            minSize=(25, 25)
        )

        if len(smiles) > 0:
            smile_detected = True

        # Draw face box
        cv2.rectangle(frame, (x,y), (x+w,y+h), (255,0,0), 2)

    current_time = time.time()

    # -------- LOGIC --------
    if smile_detected and not is_paused and current_time - last_action_time > 2:
        pyautogui.press("playpause")
        is_paused = True
        last_action_time = current_time

    elif not smile_detected and is_paused and current_time - last_action_time > 2:
        pyautogui.press("playpause")
        is_paused = False
        last_action_time = current_time

    # Display
    status = "PAUSED (SMILE)" if smile_detected else "PLAYING"
    cv2.putText(frame, status, (10,50),
                cv2.FONT_HERSHEY_SIMPLEX, 1,
                (0,255,0), 2)

    cv2.imshow("Smile Control", frame)

    if cv2.waitKey(1) & 0xFF == 27:
        break

cap.release()
cv2.destroyAllWindows()
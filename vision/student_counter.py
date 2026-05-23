import cv2
import sys
import os

# CONNECT PROJECT

sys.path.append(
    os.path.dirname(
        os.path.dirname(__file__)
    )
)

import counter_data

# LOAD FACE MODEL

face_cascade = cv2.CascadeClassifier(
    cv2.data.haarcascades +
    'haarcascade_frontalface_default.xml'
)

# OPEN CAMERA

camera = cv2.VideoCapture(0)

# HIGHER RESOLUTION

camera.set(3, 1280)
camera.set(4, 720)

if not camera.isOpened():

    print("Camera not working")
    exit()

while True:

    success, frame = camera.read()

    if not success:
        break

    # MIRROR EFFECT

    frame = cv2.flip(frame, 1)

    # CONVERT TO GRAY

    gray = cv2.cvtColor(
        frame,
        cv2.COLOR_BGR2GRAY
    )

    # IMPROVE DETECTION

    gray = cv2.equalizeHist(gray)

    # FACE DETECTION

    faces = face_cascade.detectMultiScale(
        gray,
        scaleFactor=1.1,
        minNeighbors=4,
        minSize=(40, 40)
    )

    # COUNT STUDENTS

    counter_data.student_count = len(faces)

    # DRAW RECTANGLES

    for (x, y, w, h) in faces:

        cv2.rectangle(
            frame,
            (x, y),
            (x + w, y + h),
            (0, 255, 0),
            3
        )

        cv2.putText(
            frame,
            "Student",
            (x, y - 10),
            cv2.FONT_HERSHEY_SIMPLEX,
            0.7,
            (0, 255, 255),
            2
        )

    # SHOW COUNT

    cv2.putText(
        frame,
        f'Students Detected: {counter_data.student_count}',
        (20, 50),
        cv2.FONT_HERSHEY_SIMPLEX,
        1,
        (255, 255, 0),
        3
    )

    # SHOW WINDOW

    cv2.imshow(
        'Smart AI Classroom',
        frame
    )

    # EXIT

    if cv2.waitKey(1) == 27:
        break

camera.release()
cv2.destroyAllWindows()
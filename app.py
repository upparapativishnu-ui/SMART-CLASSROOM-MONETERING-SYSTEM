from flask import Flask, render_template
import cv2
import random

app = Flask(__name__)

# LOAD FACE DETECTOR

face_cascade = cv2.CascadeClassifier(
    cv2.data.haarcascades +
    'haarcascade_frontalface_default.xml'
)

# OPEN CAMERA

camera = cv2.VideoCapture(0)

@app.route('/')
def home():

    return render_template('index.html')

@app.route('/dashboard')
def dashboard():

    students = 0

    # READ CAMERA FRAME

    success, frame = camera.read()

    if success:

        # FLIP CAMERA

        frame = cv2.flip(frame, 1)

        # CONVERT TO GRAY

        gray = cv2.cvtColor(
            frame,
            cv2.COLOR_BGR2GRAY
        )

        # BETTER FACE DETECTION

        faces = face_cascade.detectMultiScale(
            gray,
            scaleFactor=1.1,
            minNeighbors=5,
            minSize=(40, 40)
        )

        # COUNT FACES

        students = len(faces)

        print("Students Detected:", students)

    # TEMPERATURE

    temp = random.randint(24, 35)

    # FAN AI

    if temp <= 25:

        fan = "LOW"

    elif temp <= 30:

        fan = "MEDIUM"

    else:

        fan = "HIGH"

    return render_template(
        'dashboard.html',
        students=students,
        temp=temp,
        fan=fan
    )

if __name__ == '__main__':

    app.run(debug=True)
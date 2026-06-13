
# 1. Through the wall game?
#     -Pose for the wall
#     -Timer for seconds depending on difficulty
#     -Hands maybe??(optional)
import cv2
import mediapipe as mp
import os
import random
import time
import tkinter as tk
from tkinter import simpledialog


#Ask the user for difficulty

def getDifficulty():
    result = ["1"]  # default is easy

    root = tk.Tk()
    root.title("Select Difficulty")
    root.geometry("600x600")

    tk.Label(root, text="Choose your difficulty and then fit into the screen:", font=("Arial", 40)).pack(pady=10)

    for label, value in [("Easy (7s)", "1"), ("Medium (5s)", "2"), ("Hard (3s)", "3")]:
        tk.Button(
            root, text=label, width=40, height=5, font = ("Arial", 15),
            command=lambda v=value: [result.__setitem__(0, v), root.destroy()]
        ).pack(pady=5)

    root.mainloop()
    return result[0]

difficulty = getDifficulty()

def showSuccess(cap, seconds=2):
    deadline = time.time() + seconds
    while time.time() < deadline:
        success, frame = cap.read()
        if not success:
            break
        frame = cv2.resize(frame, (width, height))
        image_height, image_width, _ = frame.shape
        cv2.putText(frame, "Good job!", (image_width//2 - 120, image_height//2 - 30),
                    cv2.FONT_HERSHEY_COMPLEX, 2, (0, 200, 0), 3)
        cv2.putText(frame, "Get ready for the next pose!", (image_width//2 - 350, image_height//2 + 40),
                    cv2.FONT_HERSHEY_COMPLEX, 1.2, (0, 200, 0), 2)
        cv2.imshow('Stuff', frame)
        cv2.waitKey(1)

def showWin(cap, seconds=5):
    deadline = time.time() + seconds
    while time.time() < deadline:
        success, frame = cap.read()
        if not success:
            break
        frame = cv2.resize(frame, (width, height))
        image_height, image_width, _ = frame.shape
        cv2.putText(frame, "Good job!", (image_width//2 - 120, image_height//2 - 30),
                    cv2.FONT_HERSHEY_COMPLEX, 2, (0, 200, 0), 3)
        cv2.putText(frame, "You beat this level!", (image_width//2 - 300, image_height//2 + 40),
                    cv2.FONT_HERSHEY_COMPLEX, 1.2, (0, 200, 0), 2)
        cv2.imshow('Stuff', frame)
        cv2.waitKey(1)

def showPicture(picture, frame, t):
    overlay = cv2.imread(picture, cv2.IMREAD_UNCHANGED)  # keeps alpha channel
    overlay = cv2.resize(overlay, (width, height))

    # Split into color and alpha
    bgr = overlay[:, :, :3]
    alpha = overlay[:, :, 3] / 255.0  # normalize to 0-1

    # Blend onto frame
    x, y = 0, 0  # top-left position to place it
    for c in range(3):
        frame[y:y+overlay.shape[0], x:x+overlay.shape[1], c] = (
            alpha * bgr[:, :, c] + (1 - alpha) * frame[y:y+overlay.shape[0], x:x+overlay.shape[1], c]
        )
    image_height, image_width, _ =frame.shape
    roundedTime = round(t, 2)
    text = "Timer: "+ str(roundedTime)
    org = (image_width//2 - 85, 50)
    cv2.putText(frame, text, org, fontFace = cv2.FONT_HERSHEY_COMPLEX, fontScale = 1.5, color = (0,0,0))
#display size
width = 1100
height = 800

#Pose landmarks
mp_pose = mp.solutions.pose
pose = mp_pose.Pose()

#Pose options
options = ["treepose", "starpose", "handandfist", "head", "happy", "tpose", "onehand"]


#capture computer cam
cap = cv2.VideoCapture(0)

#Pick first pose
currentPose = random.choice(options)

#start timer
start = time.time()

wins = 0

#loop
while True:
    end = time.time()
    timepassed = end-start
    success, frame = cap.read()
    if not success:
        break
    frame = cv2.resize(frame, (width, height))
    image_height, image_width, _ =frame.shape

    frameRGB = cv2.cvtColor(frame, cv2.COLOR_BGR2RGB)
    results = pose.process(frameRGB)

    if wins >= 10:
        showWin(cap)
        break
    
    #Check time
    if difficulty == "1":
        if timepassed > 7:
            text = "You lose!"
            org = (image_width//2 - 85,200)
            cv2.putText(frame, text, org, fontFace = cv2.FONT_HERSHEY_COMPLEX, fontScale = 1.5, color = (0,0,0))
            cv2.imshow("Lose", frame)
            cv2.waitKey(3000)
            break
    elif difficulty == "2":
        if timepassed > 5:
            text = "You lose!"
            org = (image_width//2 - 85,200)
            cv2.putText(frame, text, org, fontFace = cv2.FONT_HERSHEY_COMPLEX, fontScale = 1.5, color = (0,0,0))
            cv2.imshow("Lose", frame)
            cv2.waitKey(3000)
            break
    elif difficulty == "3":
        if timepassed > 3:
            text = "You lose!"
            org = (image_width//2 - 85,200)
            cv2.putText(frame, text, org, fontFace = cv2.FONT_HERSHEY_COMPLEX, fontScale = 1.5, color = (0,0,0))
            cv2.imshow("Lose", frame)
            cv2.waitKey(3000)
            break

    #Choose landmarks needed
    if results.pose_landmarks:
        #left wrist
        leftWristX = (results.pose_landmarks.landmark[mp_pose.PoseLandmark.LEFT_WRIST].x * image_width)
        leftWristY = (results.pose_landmarks.landmark[mp_pose.PoseLandmark.LEFT_WRIST].y * image_height) 
        #right wrist
        rightWristX = (results.pose_landmarks.landmark[mp_pose.PoseLandmark.RIGHT_WRIST].x* image_width)
        rightWristY = (results.pose_landmarks.landmark[mp_pose.PoseLandmark.RIGHT_WRIST].y* image_height)
        #nose
        noseY = (results.pose_landmarks.landmark[mp_pose.PoseLandmark.NOSE].y * image_height)
        #left elbow
        leftElbowX = (results.pose_landmarks.landmark[mp_pose.PoseLandmark.LEFT_ELBOW].x * image_width)
        leftElbowY = (results.pose_landmarks.landmark[mp_pose.PoseLandmark.LEFT_ELBOW].y * image_height)
        #right elbow 
        rightElbowX = (results.pose_landmarks.landmark[mp_pose.PoseLandmark.RIGHT_ELBOW].x * image_width)
        rightElbowY = (results.pose_landmarks.landmark[mp_pose.PoseLandmark.RIGHT_ELBOW].y * image_height)
        #left shoulder
        leftShoulderX = (results.pose_landmarks.landmark[mp_pose.PoseLandmark.LEFT_SHOULDER].x * image_width)
        leftShoulderY = (results.pose_landmarks.landmark[mp_pose.PoseLandmark.LEFT_SHOULDER].y * image_height)
        #right shoulder
        rightShoulderX = (results.pose_landmarks.landmark[mp_pose.PoseLandmark.RIGHT_SHOULDER].x * image_width)
        rightShoulderY = (results.pose_landmarks.landmark[mp_pose.PoseLandmark.RIGHT_SHOULDER].y * image_height)



        if currentPose == "starpose":
            showPicture("starpose.png",frame, timepassed)
            if rightWristY < noseY and leftWristY < noseY:
                print("Wrists above nose")
                if rightWristX < rightElbowX and leftWristX > leftElbowX:
                    print("Doing pose!")
                    showSuccess(cap)
                    currentPose = random.choice(options)
                    start = time.time()
                    wins += 1



        elif currentPose == "treepose":
            showPicture("treepose.png",frame, timepassed)
            if rightWristY < noseY and leftWristY < noseY:
                print("Wrists above nose")
                if rightWristX > rightElbowX and leftWristX < leftElbowX:
                    print("Doing pose!")
                    showSuccess(cap)
                    currentPose = random.choice(options)
                    start = time.time()
                    wins += 1


        elif currentPose == "happy":
            showPicture("happy.png",frame, timepassed)
            if rightWristY < noseY and leftWristY < noseY:
                print("Wrists above nose")
                if rightWristX < rightElbowX and leftWristX > leftElbowX:
                    print("Doing pose!")
                    showSuccess(cap)
                    currentPose = random.choice(options)
                    start = time.time()
                    wins += 1


        elif currentPose == "handandfist":
            showPicture("handfist.png",frame, timepassed)
            if rightWristY < noseY and leftWristY < noseY:
                print("Wrists above nose")
                if rightWristX < rightElbowX and leftWristX > leftElbowX:
                    print("Doing pose!")
                    showSuccess(cap)
                    currentPose = random.choice(options)
                    start = time.time()
                    wins += 1


        elif currentPose == "head":
            showPicture("head.png",frame, timepassed)
            if rightElbowY < rightShoulderY and leftElbowY < leftShoulderY:
                print("Elbows raised!")
                if rightWristX > rightShoulderX and leftWristX < leftShoulderX:
                    print("Doing pose!")  
                    showSuccess(cap)              
                    currentPose = random.choice(options)
                    start = time.time()
                    wins += 1

        elif currentPose == "tpose":
            showPicture("tpose.png",frame, timepassed)
            if rightWristX < rightElbowX and leftWristX > leftElbowX:
                print("arms out!")
                WSdistanceRight = abs(rightWristY - rightShoulderY)
                WSdistanceLeft = abs(leftWristY - leftShoulderY)
                if WSdistanceLeft < 60 and WSdistanceRight < 60:
                    print("Doing pose!")  
                    showSuccess(cap)              
                    currentPose = random.choice(options)
                    start = time.time()
                    wins += 1

        elif currentPose == "onehand":
            showPicture("onehand.png",frame, timepassed)
            if rightWristX == rightElbowX and leftWristX == leftElbowX:
                print("arms out!")
            if rightWristY > noseY and leftWristY < noseY:
                print("Doing pose!") 
                showSuccess(cap)              
                currentPose = random.choice(options)
                start = time.time()
                wins += 1


    cv2.imshow('Stuff', frame)

    if cv2.waitKey(1) & 0xFF == ord('q'):
        break

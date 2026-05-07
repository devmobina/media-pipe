import cv2
import mediapipe as mp

mediapipeHands = mp.solutions.hands
hands = mediapipeHands.Hands()
Draw = mp.solutions.drawing_utils

cap = cv2.VideoCapture(0)
blue = (255, 0, 0)
green = (0, 255, 0)
red = (0, 0, 255)


def finger_open(lm, tip, pip):
    if lm[tip].y < lm[pip].y:
        return "finger open"


while True:

    _, frame = cap.read()

    frameRGB = cv2.cvtColor(frame, cv2.COLOR_BGR2RGB)
    result = hands.process(frameRGB)
    # print(result)
    # print(result.multi_hand_landmarks)

    if result.multi_hand_landmarks:
        for handsLandmark in result.multi_hand_landmarks:
            lm = hand.landmark
            for id , lm in enumerate(handsLandmark.landmark):

                h,w,c = frame.shape
                x, y = int(lm.x* w), int(lm.y*h)
                finger_open(lm, 8, 6)
                #print(id , x, y)
                if id == 4:
                    cv2.circle(frame, (x,y), 25, blue, -1)

                if id == 8:
                    cv2.circle(frame, (x,y), 25, red, -1)

                if id == 12:
                    cv2.circle(frame, (x,y), 25, blue, -1)

            Draw.draw_landmarks(frame, handsLandmark, mediapipeHands.HAND_CONNECTIONS)

    cv2.imshow("Webcam", frame)
    cv2.waitKey(1)

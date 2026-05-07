import cv2
import mediapipe as mp
import time

mpHands = mp.solutions.hands
hands = mpHands.Hands(max_num_hands=1)
draw = mp.solutions.drawing_utils

cap = cv2.VideoCapture(0)


def finger_open(lm, tip, pip):
    return lm[tip].y < lm[pip].y


closed_detected = False
# photo_name = 'test.png'
pic_counter = 0
while True:
    success, frame = cap.read()

    frameRGB = cv2.cvtColor(frame, cv2.COLOR_BGR2RGB)
    result = hands.process(frameRGB)

    if result.multi_hand_landmarks:
        for hand in result.multi_hand_landmarks:
            lm = hand.landmark
            draw.draw_landmarks(frame, hand, mpHands.HAND_CONNECTIONS)
            fingers = [
                finger_open(lm, 8, 6),
                finger_open(lm, 12, 10),
                finger_open(lm, 16, 14),
                finger_open(lm, 20, 18),
            ]

            open_count = fingers.count(True)
            # print(open_count)
            if open_count == 0 and closed_detected == False:

                temp = f"./captured_ipc/{pic_counter}.png"
                cv2.imwrite(temp, frame)
                print(f"Photo saved: {temp}")
                closed_detected = True

            if open_count > 0:
                closed_detected = False
    cv2.imshow("Fist Camera Capture", frame)

    if cv2.waitKey(1) & 0xFF == 27:
        break

cap.release()
cv2.destroyAllWindows()

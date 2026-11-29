import cv2
import mediapipe as mp
import math
import sys


mp_hands = mp.solutions.hands
hands = mp_hands.Hands(
    static_image_mode=False,
    max_num_hands=1,
    min_detection_confidence=0.7,
    min_tracking_confidence=0.5
)
mp_draw = mp.solutions.drawing_utils


cap = cv2.VideoCapture(0)
if not cap.isOpened():
    print("Error: could not open webcam (device 0). Is a camera connected and not in use by another app?", file=sys.stderr)
    sys.exit(1)
cap.set(3, 1280)  # Width
cap.set(4, 720)  # Height


rect_color = (255, 0, 255)  # Magenta
box_x, box_y = 100, 100
box_w, box_h = 150, 150


class DragRect():
    def __init__(self, posCenter, size=[150, 150]):
        self.posCenter = posCenter
        self.size = size

    def update(self, cursor):
        cx, cy = self.posCenter
        w, h = self.size


        if cx - w // 2 < cursor[0] < cx + w // 2 and \
                cy - h // 2 < cursor[1] < cy + h // 2:
            self.posCenter = cursor



rectList = []
for x in range(2):
    rectList.append(DragRect([x * 250 + 150, 150]))

while True:
    success, img = cap.read()
    if not success:
        print("Error: failed to read a frame from the webcam.", file=sys.stderr)
        break


    img = cv2.flip(img, 1)


    img_rgb = cv2.cvtColor(img, cv2.COLOR_BGR2RGB)
    results = hands.process(img_rgb)

    if results.multi_hand_landmarks:
        for hand_landmarks in results.multi_hand_landmarks:

            mp_draw.draw_landmarks(img, hand_landmarks, mp_hands.HAND_CONNECTIONS)


            h, w, c = img.shape

            x1, y1 = int(hand_landmarks.landmark[8].x * w), int(hand_landmarks.landmark[8].y * h)
            x2, y2 = int(hand_landmarks.landmark[4].x * w), int(hand_landmarks.landmark[4].y * h)


            length = math.hypot(x2 - x1, y2 - y1)


            cv2.circle(img, (x1, y1), 10, (255, 0, 255), cv2.FILLED)  # Index
            cv2.circle(img, (x2, y2), 10, (255, 0, 255), cv2.FILLED)  # Thumb
            cv2.line(img, (x1, y1), (x2, y2), (255, 0, 255), 3)


            cx, cy = (x1 + x2) // 2, (y1 + y2) // 2
            cv2.circle(img, (cx, cy), 10, (255, 0, 255), cv2.FILLED)

            if length < 40:
                cv2.circle(img, (cx, cy), 15, (0, 255, 0), cv2.FILLED)  # Turn green


                for rect in rectList:
                    rect.update((cx, cy))


    imgNew = img.copy()
    for rect in rectList:
        px, py = rect.posCenter
        w, h = rect.size
        cv2.rectangle(imgNew, (px - w // 2, py - h // 2),
                      (px + w // 2, py + h // 2), rect_color, cv2.FILLED)

    alpha = 0.5
    mask = imgNew.astype(bool)
    out = img.copy()
    cv2.addWeighted(imgNew, alpha, img, 1 - alpha, 0, img)

    cv2.imshow("Gesture Control", img)


    if cv2.waitKey(1) & 0xFF == ord('q'):
        break

cap.release()
cv2.destroyAllWindows()

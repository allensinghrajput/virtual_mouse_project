import cv2
import mediapipe as mp
import pyautogui
import numpy as np

cam = cv2.VideoCapture(0)

# Screen size
screen_w, screen_h = pyautogui.size()

# MediaPipe Hands
mp_hands = mp.solutions.hands

hands = mp_hands.Hands(
    static_image_mode=False,
    max_num_hands=1,
    min_detection_confidence=0.7,
    min_tracking_confidence=0.7
)

mp_draw = mp.solutions.drawing_utils

# Previous mouse coordinates
prev_x = 0
prev_y = 0

# Previous scroll position
prev_scroll_y = 0

# Smoothness
smoothening = 4

# Cursor speed
speed = 1.5

# Click control
clicking = False

while True:

    success, frame = cam.read()

    if not success:
        break

    # Flip frame horizontally
    frame = cv2.flip(frame, 1)

    h, w, _ = frame.shape

    # Convert BGR → RGB
    rgb = cv2.cvtColor(frame, cv2.COLOR_BGR2RGB)

    # Process hand detection
    results = hands.process(rgb)

    if results.multi_hand_landmarks:

        for hand_landmarks in results.multi_hand_landmarks:

            # Draw hand skeleton
            mp_draw.draw_landmarks(
                frame,
                hand_landmarks,
                mp_hands.HAND_CONNECTIONS
            )

            landmarks = hand_landmarks.landmark

            # ---------------- INDEX FINGER ----------------

            index_x = int(landmarks[8].x * w)
            index_y = int(landmarks[8].y * h)

            # ---------------- THUMB ----------------

            thumb_x = int(landmarks[4].x * w)
            thumb_y = int(landmarks[4].y * h)

            # ---------------- MIDDLE FINGER ----------------

            middle_x = int(landmarks[12].x * w)
            middle_y = int(landmarks[12].y * h)

            # Draw circles
            cv2.circle(frame,
                       (index_x, index_y),
                       10,
                       (255, 0, 255),
                       cv2.FILLED)

            cv2.circle(frame,
                       (thumb_x, thumb_y),
                       10,
                       (0, 255, 0),
                       cv2.FILLED)

            cv2.circle(frame,
                       (middle_x, middle_y),
                       10,
                       (255, 255, 0),
                       cv2.FILLED)

            # ---------------- CURSOR MOVEMENT ----------------

            screen_x = (screen_w / w * index_x) * speed
            screen_y = (screen_h / h * index_y) * speed

            # Keep inside screen
            screen_x = np.clip(screen_x, 0, screen_w)
            screen_y = np.clip(screen_y, 0, screen_h)

            # Smooth movement
            curr_x = prev_x + (screen_x - prev_x) / smoothening
            curr_y = prev_y + (screen_y - prev_y) / smoothening

            # Move mouse
            pyautogui.moveTo(curr_x, curr_y)

            # Update previous position
            prev_x = curr_x
            prev_y = curr_y


            
# ---------------- CLICK GESTURE ----------------

            click_distance = np.hypot(
                index_x - thumb_x,
                index_y - thumb_y
            )

            cv2.putText(frame,
                        f'Click Distance: {int(click_distance)}',
                        (20, 50),
                        cv2.FONT_HERSHEY_SIMPLEX,
                        1,
                        (0, 255, 255),
                        2)

            if click_distance < 30:

                cv2.putText(frame,
                            'CLICK',
                            (20, 100),
                            cv2.FONT_HERSHEY_SIMPLEX,
                            1,
                            (0, 0, 255),
                            3)

                if not clicking:
                    pyautogui.click()
                    clicking = True

            else:
                clicking = False

            # ---------------- SCROLL GESTURE ----------------

            scroll_distance = np.hypot(
                index_x - middle_x,
                index_y - middle_y
            )

            if scroll_distance < 25:

                cv2.putText(frame,
                            'SCROLL MODE',
                            (20, 150),
                            cv2.FONT_HERSHEY_SIMPLEX,
                            1,
                            (255, 255, 0),
                            3)

                # Scroll direction
                scroll_amount = prev_scroll_y - index_y

                # Smooth scrolling
                pyautogui.scroll(int(scroll_amount / .1))

            # Update previous scroll position
            prev_scroll_y = index_y

    # Show window
    cv2.imshow("AI Virtual Mouse", frame)

    # ESC to exit
    if cv2.waitKey(1) & 0xFF == 27:
        break

cam.release()
cv2.destroyAllWindows()
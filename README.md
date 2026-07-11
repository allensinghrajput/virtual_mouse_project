# AI Virtual Mouse

![Project Banner](assets/header.png)

A virtual mouse built using **Python**, **OpenCV**, **MediaPipe**, and **PyAutoGUI** that allows users to control the mouse pointer using hand gestures captured through a webcam.

Instead of using a physical mouse, the application tracks hand landmarks in real time and translates specific gestures into cursor movement, clicking, and scrolling.

---

## Demo

![Application Demo](assets/demo.gif)

---

## Overview

This project uses Google's MediaPipe Hands model to detect 21 hand landmarks from a live webcam feed. The position of the index finger is continuously mapped to the screen resolution to control the mouse pointer.

Additional gestures are used to perform common mouse actions.

- Move the cursor with the index finger
- Pinch thumb and index finger to perform a left click
- Bring the index and middle finger together to enter scroll mode

The application also applies cursor smoothing to reduce jitter and create a more natural movement.

---

## Screenshots

| Live Detection | Scroll Mode |
|----------------|-------------|
| ![](assets/screenshot-main.png) | ![](assets/screenshot-scroll.png) |

---

## Architecture

![](assets/architecture.png)

The workflow is straightforward:

1. Capture webcam frames.
2. Detect hand landmarks using MediaPipe.
3. Convert landmark positions into screen coordinates.
4. Smooth the movement.
5. Execute mouse events using PyAutoGUI.

---

## Project Structure

![](assets/project-structure.png)

```
AI-Virtual-Mouse/
│
├── assets/
│   ├── header.png
│   ├── demo.gif
│   ├── screenshot-main.png
│   ├── screenshot-scroll.png
│   ├── architecture.png
│   ├── project-structure.png
│   └── gestures.png
│
├── main.py
├── requirements.txt
└── README.md
```

---

## Installation

Clone the repository.

```bash
git clone https://github.com/yourusername/AI-Virtual-Mouse.git
```

Move into the project.

```bash
cd AI-Virtual-Mouse
```

Install the required packages.

```bash
pip install -r requirements.txt
```

or

```bash
pip install opencv-python mediapipe pyautogui numpy
```

---

## Running

```bash
python main.py
```

Press **ESC** at any time to close the application.

---

## Hand Gestures

![](assets/gestures.png)

| Gesture | Action |
|----------|--------|
| Index Finger | Move Cursor |
| Thumb + Index Finger | Left Click |
| Index + Middle Finger | Scroll |

---

## Technologies Used

- Python
- OpenCV
- MediaPipe
- NumPy
- PyAutoGUI

---

## Future Work

Some improvements planned for future versions include:

- Right-click gesture
- Drag and drop support
- Gesture customization
- Multiple hand support
- Volume and brightness controls
- Better gesture recognition
- Cross-platform compatibility

---

## Acknowledgements

This project makes use of the following open-source libraries:

- OpenCV
- MediaPipe
- PyAutoGUI
- NumPy

---

## License

This project is released under the MIT License.
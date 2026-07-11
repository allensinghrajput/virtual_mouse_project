# AI Virtual Mouse

A computer vision-based virtual mouse that uses hand gestures to control the cursor in real time. Built with **Python**, **OpenCV**, **MediaPipe**, and **PyAutoGUI**, it enables touch-free cursor movement, clicking, and scrolling using a standard webcam.

---

## Preview

![Application Screenshot](assets/screenshot.gif)

---

## Usage

1. Run the application.

```bash
python main.py
```

2. Allow the webcam to open.

3. Control the mouse using the following gestures:

| Gesture | Action |
|----------|--------|
| ☝️ Index Finger | Move Cursor |
| 🤏 Thumb + Index Finger | Left Click |
| ✌️ Index + Middle Finger | Scroll |

---

## Exit

Press **ESC** at any time to close the application.

---

## Features

- Real-time hand tracking
- Cursor movement
- Click gesture
- Scroll gesture
- Smooth cursor control
- Lightweight and easy to run

---

## Architecture

![Architecture](assets/architecture.png)

---

## Project Structure

![Project Structure](assets/project-structure.png)

```
AI-Virtual-Mouse/
│
├── assets/
├── main.py
├── requirements.txt
└── README.md
```

---

## Installation

```bash
git clone https://github.com/yourusername/AI-Virtual-Mouse.git
cd AI-Virtual-Mouse
pip install -r requirements.txt
python main.py
```

Press **ESC** to exit.

---

## Technologies

- Python
- OpenCV
- MediaPipe
- PyAutoGUI
- NumPy

---

## Future Improvements

- Right-click gesture
- Drag & Drop
- Multi-hand support
- Gesture customization

---

## License

MIT License
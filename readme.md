# opencvdoom: hand-gesture box dragging

A small computer-vision project that lets you move on-screen boxes with your hand, using your webcam, [OpenCV](https://opencv.org/) and [MediaPipe Hands](https://developers.google.com/mediapipe).

The script opens a mirrored webcam view with two semi-transparent magenta boxes. MediaPipe tracks one hand. When you pinch your thumb and index finger together over a box, you can drag that box around the screen.

## Demo

<!-- Add a screen recording here, e.g. ![demo](docs/demo.gif) -->
_Demo GIF coming soon._

## Requirements

- Python 3.9 to 3.12 (the MediaPipe versions that still include the `mp.solutions` API do not ship wheels for newer Pythons)
- A webcam
- The packages in `requirements.txt`: `opencv-python` and `mediapipe` (below 0.10.31)

## Setup

```bash
git clone https://github.com/TheVoidJulius/opencvdoom.git
cd opencvdoom
python -m venv .venv
# Windows: .venv\Scripts\activate
# macOS/Linux: source .venv/bin/activate
pip install -r requirements.txt
```

## Run

```bash
python opencv/tracker.py
```

A window titled **Gesture Control** opens using camera device `0`. If no camera can be opened, the script prints an error and exits.

## How to use it

| Action | What happens |
| --- | --- |
| Show one hand to the camera | Hand landmarks are drawn. Your thumb tip, index fingertip and the point between them are marked with magenta circles. |
| Pinch thumb and index finger together | When the fingertips are closer than about 40 px, the midpoint circle turns green: you are "grabbing". |
| Keep pinching and move your hand over a box | The box's centre follows the pinch point, so you can drag it. |
| Open your fingers | The box stays where you left it. |
| Press `q` | Quit. |

Tips:
- The view is mirrored, so it behaves like a mirror.
- Only one hand is tracked at a time.
- Good, even lighting improves tracking.

## How it works

`opencv/tracker.py`:
1. Captures frames from the webcam (it requests 1280x720) and flips them horizontally.
2. Runs MediaPipe Hands on each frame to get 21 hand landmarks.
3. Takes landmark 8 (index fingertip) and landmark 4 (thumb tip), and measures the distance between them.
4. If the distance is under 40 px, every box that contains the midpoint is moved so that it is centred on the midpoint.
5. Draws the boxes and blends them onto the frame at 50% opacity.

You can change the number, position or size of the boxes where `rectList` is built in `tracker.py`.

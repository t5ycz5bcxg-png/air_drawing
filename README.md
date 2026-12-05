# Air Drawing Using Hand Gestures

A Python webcam application that lets users draw without touching a mouse or screen. It uses MediaPipe hand landmarks and OpenCV to turn finger movements into digital strokes.

## Features
- Draw with the index finger raised and middle finger lowered.
- Raise both fingers and hover over a toolbar button for about 12 frames to select a color, erase, clear or save.
- Lower the index finger to pause drawing.
- Save artwork as PNG files in the `drawings` folder.

## Installation
Use Python 3.11 (recommended). In the project directory:

```sh
python3.11 -m venv .venv
source .venv/bin/activate
python -m pip install -r requirements.txt
python main.py
```

On macOS, if the default camera is black or unavailable, try `CAMERA_INDEX=1 python main.py`. The camera index is configurable; index 1 worked on the tested Mac.

Allow camera access if macOS asks. Keep your hand upright and visible in good lighting. Press Q or Escape to quit, C to clear, and S to save.

## How it works
MediaPipe provides 21 hand landmarks. The program compares the vertical positions of finger tips and joints to distinguish drawing and selection gestures. Consecutive index-finger positions are connected on a separate drawing canvas using OpenCV. The canvas is overlaid on the mirrored camera image. NumPy stores the canvas and creates its overlay mask. The application uses a pretrained hand tracker, not a model trained for this project.

## Demo
![Air Drawing demonstration](demo.png)

Actual macOS test showing red drawing strokes, hand landmarks and eraser selection.

## Limitations
Gesture detection assumes an upright hand and may be less reliable in poor lighting or with rotated hands. A working webcam is required.

## References and assistance
- [MediaPipe](https://github.com/google-ai-edge/mediapipe): pretrained hand landmark detection.
- [OpenCV](https://docs.opencv.org/): camera capture, drawing, display and image saving.
- [NumPy](https://numpy.org/): canvas arrays and masking.
- OpenAI ChatGPT: generated the initial application code and README with the student's requested project concept. ChatGPT also assisted with camera troubleshooting and documentation. The student selected the project concept, installed dependencies, tested the application on an Apple M4 Mac, and captured the demonstration screenshot.

## License
MIT. See LICENSE. Third-party libraries retain their own licenses.

## Live Web Application

Try Air Drawing directly in your browser:

https://t5ycz5bcxg-png.github.io/air_drawing/

No installation is required.

### How to Use

1. Open the website.
2. Click Start Camera and allow camera access.
3. Raise your index finger to draw.
4. Raise your index and middle fingers to select tools.
5. Use the color, eraser, clear, and save functions.
6. Click Stop Camera when finished.

### Web Technologies

- HTML
- CSS
- JavaScript
- MediaPipe Hands
- GitHub Pages

The browser version was tested successfully on Safari
on an Apple M4 Mac.

The web version was developed with assistance from
OpenAI ChatGPT. The student deployed the website
using GitHub Pages and tested its functionality.

The original Python version is also available
in this repository.

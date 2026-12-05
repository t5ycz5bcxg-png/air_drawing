"""Webcam air painter. Index finger draws; index + middle finger selects."""
from datetime import datetime
from pathlib import Path
import cv2
import mediapipe as mp
import numpy as np

COLORS = [(255, 100, 40), (60, 220, 80), (40, 70, 255), (255, 255, 255)]
LABELS = ['Blue', 'Green', 'Red', 'White', 'Eraser', 'Clear', 'Save']

def save(canvas):
    folder = Path('drawings')
    folder.mkdir(exist_ok=True)
    path = folder / datetime.now().strftime('%Y%m%d_%H%M%S_%f.png')
    if not cv2.imwrite(str(path), canvas):
        raise OSError('Could not save drawing')
    return str(path)

def main():
    cap = cv2.VideoCapture(int(__import__("os").environ.get("CAMERA_INDEX", "0")))
    if not cap.isOpened():
        cap.release()
        raise RuntimeError('Cannot open camera. Check camera permissions.')
    canvas = None
    previous = None
    selected = 0
    hover = None
    held = 0
    message = 'Ready'
    try:
        with mp.solutions.hands.Hands(max_num_hands=1, min_detection_confidence=.65, min_tracking_confidence=.65) as hands:
            while True:
                ok, frame = cap.read()
                if not ok:
                    print('Camera frame unavailable')
                    break
                frame = cv2.resize(cv2.flip(frame, 1), (840, 600))
                if canvas is None:
                    canvas = np.zeros_like(frame)
                result = hands.process(cv2.cvtColor(frame, cv2.COLOR_BGR2RGB))
                mode = 'Pause'
                if result.multi_hand_landmarks:
                    hand = result.multi_hand_landmarks[0]
                    p = hand.landmark
                    x, y = int(p[8].x*840), int(p[8].y*600)
                    index = p[8].y < p[6].y
                    middle = p[12].y < p[10].y
                    if index and middle:
                        mode = 'Select'
                        previous = None
                        slot = x//120 if 0 <= x < 840 and 0 <= y < 65 else None
                        held = held+1 if slot is not None and slot == hover else 0
                        hover = slot
                        if held == 12:
                            if slot < 5:
                                selected = slot
                                message = LABELS[slot]
                            elif slot == 5:
                                canvas.fill(0)
                                message = 'Cleared'
                            else:
                                message = 'Saved: ' + Path(save(canvas)).name
                    elif index and not middle and 0 <= x < 840 and 65 <= y < 600:
                        mode = 'Erase' if selected == 4 else 'Draw'
                        color = (0,0,0) if selected == 4 else COLORS[selected]
                        width = 35 if selected == 4 else 6
                        cv2.line(canvas, previous or (x,y), (x,y), color, width, cv2.LINE_AA)
                        previous = (x,y)
                        hover, held = None, 0
                    else:
                        previous = None
                        hover, held = None, 0
                    mp.solutions.drawing_utils.draw_landmarks(frame, hand, mp.solutions.hands.HAND_CONNECTIONS)
                else:
                    previous = None
                    hover, held = None, 0
                mask = np.any(canvas != 0, axis=2)
                frame[mask] = canvas[mask]
                for i, label in enumerate(LABELS):
                    x0 = i*120
                    cv2.rectangle(frame,(x0,0),(x0+119,64),(40,40,40),-1)
                    cv2.putText(frame,label,(x0+10,38),cv2.FONT_HERSHEY_SIMPLEX,.65,COLORS[i] if i<4 else (255,255,255),2)
                    if i == selected:
                        cv2.rectangle(frame,(x0+2,2),(x0+117,62),(0,220,255),2)
                cv2.rectangle(frame,(0,565),(840,600),(25,25,25),-1)
                cv2.putText(frame, f'{mode} | {message} | Q: quit C: clear S: save', (10,588),cv2.FONT_HERSHEY_SIMPLEX,.48,(255,255,255),1)
                cv2.imshow('Air Drawing',frame)
                key = cv2.waitKey(1)&255
                if key in (ord('q'),27): break
                if key == ord('c'): canvas.fill(0); previous=None; message='Cleared'
                if key == ord('s'): message='Saved: '+Path(save(canvas)).name
    finally:
        cap.release()
        cv2.destroyAllWindows()

if __name__ == '__main__':
    main()

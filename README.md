# Smile-Control Media Player

A computer vision project that controls media playback using facial expressions. The system detects a smile through a webcam and automatically pauses or resumes media playback using keyboard media keys.

## Features

* Real-time face detection using OpenCV
* Smile detection using Haar Cascade classifiers
* Automatic play/pause control with `pyautogui`
* Simple webcam-based interaction

## Technologies Used

* Python
* OpenCV
* PyAutoGUI

## Installation

```bash
pip install opencv-python pyautogui
```

## Run the Project

```bash
python smile_control.py
```

## Controls

* **Smile** → Pause media
* **No smile** → Resume media
* **ESC key** → Exit the application

## Future Improvements

* Eye blink detection
* Multiple gesture controls
* Deep learning based facial expression recognition
* Cross-platform media integration

## Author

Shone Sajan

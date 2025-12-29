# 🤟 Real-Time Sign Language Detector

A Python-based **real-time hand gesture recognition** system that uses **MediaPipe**, **OpenCV**, and **Tkinter** to detect and visualize common hand gestures such as thumbs up, peace sign, OK, fist, open palm, and pointing.

---

## 📸 Features

- 🖐️ **Real-time hand gesture detection** using MediaPipe.
- 🪟 **Interactive GUI** built with Tkinter.
- ⚙️ **Customizable parameters** via `config.py`.
- 🧠 **Gesture stabilization** to prevent flickering.
- 💬 **Displays confidence score** for recognized gestures.
- ✅ **Supports six gestures**:
  - 👍 Thumbs Up  
  - ✌️ Peace (V)  
  - 👌 OK Sign  
  - ✊ Fist  
  - 🖐️ Open Palm  
  - ☝️ Pointing Up  

---

## 🧩 Project Structure

```

.
├── camera_handler.py     # Handles webcam input and frame preprocessing
├── config.py             # Configuration file with color and system settings
├── gesture_detector.py   # Detects and classifies gestures using MediaPipe
├── main.py               # Main application entry point
├── ui_manager.py         # Manages Tkinter-based GUI components

````

---

## ⚙️ Installation

### 2️⃣ Create a virtual environment

```bash
python3 -m venv venv
source venv/bin/activate   # For Windows: venv\Scripts\activate
```

### 3️⃣ Install dependencies

```bash
pip install opencv-python mediapipe pillow
```

---

## 🚀 Usage

Run the main script:

```bash
python main.py
```

Once launched:

* The webcam feed will open.
* Detected gestures appear on-screen with a confidence score.
* Supported gestures are displayed in a guide panel.
* Click **Exit** or close the window to quit the app.

---

## ⚙️ Configuration

All configurable settings are defined in `config.py`:

```python
CAMERA_INDEX = 0
FRAME_WIDTH = 640
FRAME_HEIGHT = 480
MIN_DETECTION_CONFIDENCE = 0.7
GESTURE_HISTORY_SIZE = 5
```

You can change frame size, gesture detection thresholds, or UI colors easily.

---

## 🧠 How It Works

1. **CameraHandler**
   Captures frames from your webcam, flips them, and adds overlays.

2. **GestureDetector**
   Uses MediaPipe Hands to extract landmarks, computes distances, and classifies gestures.

3. **UIManager**
   Displays video feed, gesture text, confidence score, and supported gestures in a styled interface.

4. **main.py**
   Ties everything together — runs the event loop, updates the UI, and manages cleanup.

---

## 🖥️ Example Gestures

| Gesture | Output    | Confidence |
| ------- | --------- | ---------- |
| 👍      | Thumbs Up | ~95%       |
| ✌️      | Peace     | ~92%       |
| 👌      | OK        | ~90%       |
| ✊       | Fist      | ~93%       |
| 🖐️     | Palm      | ~94%       |
| ☝️      | Pointing  | ~91%       |

---

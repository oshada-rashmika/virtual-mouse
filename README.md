# 🖐️ NeuroCursor: The "Minority Report" Virtual Mouse

[![Python](https://img.shields.io/badge/Python-3.x-blue?style=for-the-badge&logo=python)](https://www.python.org/)
[![OpenCV](https://img.shields.io/badge/OpenCV-Computer_Vision-green?style=for-the-badge&logo=opencv)](https://opencv.org/)
[![MediaPipe](https://img.shields.io/badge/MediaPipe-Hand_Tracking-orange?style=for-the-badge&logo=google)](https://mediapipe.dev/)
[![Version](https://img.shields.io/badge/Version-1.0-red?style=for-the-badge)](https://github.com/)

> **"Who needs a mousepad when you have Computer Vision?"**

**NeuroCursor** is an AI-powered, touch-free interface that transforms your webcam into a high-precision input device. Inspired by the sci-fi interfaces of *Minority Report*, this project leverages **MediaPipe's** graph-based hand tracking and **OpenCV's** image processing to map physical hand coordinates to screen pixels in real-time.

---

## 🚀 Features (v1.0)

* **🖱️ Cursor Control:** Smooth, real-time cursor tracking using the Index Finger.
* **🤏 Click Activation:** Geometric "Pinch" detection using Euclidean distance thresholds.
* **📜 Smart Scrolling:** Two-finger gesture recognition for scrolling pages.
* **🎯 Dynamic Sensitivity:** An adjustable "Active Region" (Green Box) allows you to reach the entire screen with minimal hand movement.
* **📉 Jitter Reduction:** Implemented a "Dead Zone" and moving average algorithm to stabilize the cursor.

---

## 🧠 The Math Behind the Magic

This isn't just an API call; it's Applied Geometry.

### 1. Coordinate Mapping (Linear Interpolation)
To map the webcam coordinates $(x_{cam}, y_{cam})$ to the screen resolution $(W_{screen}, H_{screen})$, we don't map 1:1. We map a smaller **Active Region** to the full screen to prevent arm fatigue.

The transformation for the X-axis is defined as:

$$
x_{screen} = \frac{(x_{cam} - x_{min}) \times W_{screen}}{(x_{max} - x_{min})}
$$

Where $x_{min}$ and $x_{max}$ define the boundaries of our "Green Box" (Active Region).

### 2. Gesture Detection (Euclidean Distance)
To detect a "Click," we calculate the distance between the **Index Finger Tip** ($P_1$) and the **Thumb Tip** ($P_2$). If the distance $D$ falls below a specific pixel threshold (e.g., 40px), a click is registered.

$$
D = \sqrt{(x_2 - x_1)^2 + (y_2 - y_1)^2}
$$

We use `math.hypot(dx, dy)` for optimized calculation in the render loop.

---

## 🛠️ Installation & Usage

### Prerequisites
Ensure you have Python installed. Then, grab the dependencies:

```bash
pip install opencv-python mediapipe pyautogui numpy
```
### Running the Engine
Clone the repo and fire up the script:

```bash
git clone https://github.com/oshada-rashmika/virtual-mouse.git
cd virtual-mouse
python virtual_mouse.py
```

### 🎮 Controls
<b>Index Finger Up:</b> Move Cursor
<b>Index + Thumb Pinch:</b> Left Click
<b>Index + Middle Finger Up:</b> Scroll Mode

---

## ⚙️ Customization
Open _virtual_mouse.py_ to tweak the physics engine:
- **Sensitivity:** Change frame_reduction = 150 (Higher = More Sensitive/Less Arm Movement).
- **Smoothness:** Change smoothening = 7 (Higher = Smoother but more latency).

---

### 🔮 Roadmap (Stay Tuned!)
We are just getting started. Version 2.0 is already in the lab with plans for:
- **Drag & Drop:** Time-based gesture holding state machines.
- **Right Click:** Middle-finger pinch detection.
- **Voice Integration:** "Computer, scroll down."
- **AI Gesture Macros:** "Peace Sign" to take a screenshot.

---

### 🤝 Contributing
Got an idea to make this smoother? Faster? More Sci-Fi? Fork the repo, create a branch, and submit a PR!

---

**_Built with 💻 and ☕ by Oshada Rashmika Rodrigo aka Damien Vale De Silva Rodrigo_**

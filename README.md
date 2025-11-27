# 🚑 Smart Ambulance Detection

Smart Ambulance Detection is a YOLO computer-vision based system designed to automatically detect ambulances from images, videos, or live camera feeds. It can be used in real-time traffic management, emergency vehicle prioritization, and smart-city or IoT systems.

---

## 📌 Features

- ✔️ Detect ambulances in images, videos, and live camera feeds  
- ✔️ Pre-trained model included (train your own using `train.ipynb`)  
- ✔️ Real-time detection with bounding boxes and confidence scores  
- ✔️ Automatic output saving in `runs/detect/ambulance-detection/`  
- ✔️ IoT integration with **ESP-32** (optional) using `esp-32-ambulance.ino`  
- ✔️ Easy to run and modify

---

## 📁 Project Structure

├── model/ yolov8n.pt
├── runs/detect/ambulance-detection/ # Saved detection outputs
├── app.py # Main detection script
├── train.ipynb # Model training notebook
├── dataset.zip # Dataset used for training 
├── esp-32-ambulance.ino # IoT integration (ESP32 script)
└── README.md # Project documentation

## 🛠️ Installation

### 1️⃣ Clone the repository  
```git clone https://github.com/iamsinchana/smart-ambulance-detection.git```
```cd smart-ambulance-detection```


### 2️⃣ (Optional but recommended) Create a virtual environment
```python3 -m venv venv```
```source venv/bin/activate```     # macOS/Linux
# OR
```venv\Scripts\activate```        # Windows

### 3️⃣ Install required libraries
```pip install -r requirements.txt```


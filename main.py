import cv2
from ultralytics import YOLO
import streamlit as st
import numpy as np

# Load your trained YOLOv8 model (update this path)
model = YOLO(r"runs/detect/ambulance-detection/weights/best.pt")

# Set page config and simple dark theme CSS
st.set_page_config(page_title="Ambulance Detection", layout="wide")
st.markdown("""
<style>
    .stApp, .main {
        background-color: #121212;
        color: white;
        font-family: 'Segoe UI', Tahoma, Geneva, Verdana, sans-serif;
    }
    h1, h2, h3 {
        color: #1de9b6;
        text-align: center;
        font-weight: 700;
    }
    .status-green {
        color: #00ff7f;
        font-size: 3rem;
        font-weight: 900;
        text-align: center;
        margin-bottom: 1rem;
    }
    .status-red {
        color: #ff1744;
        font-size: 3rem;
        font-weight: 900;
        text-align: center;
        margin-bottom: 1rem;
    }
    .explanation {
        color: #aaa;
        font-size: 1.2rem;
        max-width: 700px;
        margin: 0 auto 2rem auto;
        text-align: center;
    }
</style>
""", unsafe_allow_html=True)

st.title("🚑 Ambulance Detection Dashboard")

# Webcam feed placeholder
frame_placeholder = st.empty()
# Light status placeholder
status_placeholder = st.empty()
explanation_placeholder = st.empty()

# Open webcam
cap = cv2.VideoCapture(0, cv2.CAP_DSHOW)
if not cap.isOpened():
    st.error("Cannot open webcam")
    st.stop()

while True:
    ret, frame = cap.read()
    if not ret:
        st.error("Failed to get frame from webcam.")
        break

    results = model.predict(frame, conf=0.3 )

    ambulance_detected = False
    for result in results:
        if len(result.boxes) > 0:
            for cls_id in result.boxes.cls:
                if result.names[int(cls_id)] == "ambulance":
                    ambulance_detected = True
                    break
        if ambulance_detected:
            break

    annotated_frame = results[0].plot()
    annotated_frame = cv2.cvtColor(annotated_frame, cv2.COLOR_BGR2RGB)
    frame_placeholder.image(annotated_frame, channels="RGB")

    if ambulance_detected:
        status_placeholder.markdown('<div class="status-green">🟢 Ambulance Detected</div>', unsafe_allow_html=True)
        explanation_placeholder.markdown('<div class="explanation">An ambulance is detected. Traffic lights turn green to allow passage.</div>', unsafe_allow_html=True)
    else:
        status_placeholder.markdown('<div class="status-red">🔴 No Ambulance Detected</div>', unsafe_allow_html=True)
        explanation_placeholder.markdown('<div class="explanation">No ambulance detected. Traffic lights remain red.</div>', unsafe_allow_html=True)

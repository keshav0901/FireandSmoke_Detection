
# import streamlit as st
# import cv2
# import tempfile
# from ultralytics import YOLO
# from PIL import Image
# import numpy as np
# import time
# import os

# # Define paths
# model_path = "D:/agun/NEWFireSmokeDataset_YoloModels/FireSmokeDetection/yolov11_custom5_optimized43/weights/best.pt"

# # Load the trained YOLOv11 model
# @st.cache_resource
# def load_model():
#     return YOLO(model_path)

# model = load_model()

# # Set page configuration
# st.set_page_config(page_title="Fire and Smoke Detection", layout="wide")

# # Title and description
# st.title("🔥 Fire and Smoke Detection with YOLOv11")
# st.write("Choose to process a video file or use your webcam for real-time fire and smoke detection.")

# # Sidebar for settings
# with st.sidebar:
#     st.header("⚙️ Settings")
#     confidence_threshold = st.slider("Confidence Threshold", 0.1, 1.0, 0.41, step=0.01)
#     st.write(f"Selected Confidence: **{confidence_threshold:.2f}**")
#     st.caption("Adjust this to control detection strictness (0.41 recommended for best balance).")

# # Mode selection
# mode = st.selectbox("Select Mode", ["Video Upload", "Webcam"])

# def process_video(video_file, confidence_threshold):
#     """Process an uploaded video and display detections with given confidence."""
#     temp_video_path = tempfile.NamedTemporaryFile(delete=False, suffix=".mp4").name
#     with open(temp_video_path, "wb") as f:
#         f.write(video_file.read())

#     cap = cv2.VideoCapture(temp_video_path)
#     if not cap.isOpened():
#         st.error(f"Error: Could not open video {temp_video_path}")
#         return

#     frame_placeholder = st.image([], channels="BGR", use_container_width=True)

#     while cap.isOpened():
#         ret, frame = cap.read()
#         if not ret:
#             break

#         results = model.predict(frame, imgsz=640, conf=confidence_threshold)
#         annotated_frame = results[0].plot()
#         frame_placeholder.image(annotated_frame, channels="BGR", use_container_width=True)
#         time.sleep(0.01)

#     cap.release()
#     os.remove(temp_video_path)
#     st.success("✅ Video processing complete.")

# def process_webcam(confidence_threshold):
#     """Process webcam feed and display with given confidence."""
#     st.warning("Webcam mode may have slight delay. Press 'Stop Webcam' to end.")
#     frame_placeholder = st.empty()
#     stop_button = st.button("Stop Webcam")

#     cap = cv2.VideoCapture(0)
#     if not cap.isOpened():
#         st.error("Error: Could not open webcam")
#         return

#     while cap.isOpened() and not stop_button:
#         ret, frame = cap.read()
#         if not ret:
#             st.error("Error: Failed to capture webcam frame")
#             break

#         results = model.predict(frame, imgsz=640, conf=confidence_threshold)
#         annotated_frame = results[0].plot()

#         annotated_frame_rgb = cv2.cvtColor(annotated_frame, cv2.COLOR_BGR2RGB)
#         frame_pil = Image.fromarray(annotated_frame_rgb)
#         frame_placeholder.image(frame_pil, caption="📷 Webcam Feed", use_container_width=True)

#         time.sleep(0.1)

#     cap.release()
#     st.write("✅ Webcam feed stopped")

# # Handle selected mode
# if mode == "Video Upload":
#     uploaded_video = st.file_uploader("Upload a video file", type=["mp4", "avi"])
#     if uploaded_video is not None:
#         st.video(uploaded_video)
#         if st.button("Process Video"):
#             with st.spinner("Processing video..."):
#                 process_video(uploaded_video, confidence_threshold)
# else:
#     if st.button("Start Webcam"):
#         process_webcam(confidence_threshold)

# st.write("🔧 Developed using Ultralytics YOLOv11 and Streamlit.")























# import streamlit as st
# import cv2
# import tempfile
# from ultralytics import YOLO
# from PIL import Image
# import numpy as np
# import time
# import os
# import random
# import pandas as pd
# from datetime import datetime

# # ==================== Config ====================
# MODEL_PATH = "D://agun//NEWFireSmokeDataset_YoloModels//FireSmokeDetection//yolov11_custom5_optimized43//weights//best.pt"

# @st.cache_resource
# def load_model():
#     return YOLO(MODEL_PATH)

# model = load_model()

# st.set_page_config(page_title="🔥 Fire and Smoke Detection", layout="wide")
# st.title("🔥 Fire, Smoke & Heat Detection with YOLOv11")
# st.write("Upload a video or use webcam to detect fire, smoke, or heated environment with simulated temperatures.")

# # Sidebar controls
# with st.sidebar:
#     st.header("⚙️ Settings")
#     confidence_threshold = st.slider("Confidence Threshold", 0.1, 1.0, 0.41, step=0.01)
#     st.write(f"Selected Confidence: **{confidence_threshold:.2f}**")
#     st.caption("Lower = more detections, Higher = stricter")

# # Define zone (x, y, width, height) in frame (static for now, can be dynamic)
# ZONE_X, ZONE_Y, ZONE_W, ZONE_H = 100, 100, 400, 300

# def is_inside_zone(box):
#     x1, y1, x2, y2 = box
#     cx, cy = (x1 + x2) / 2, (y1 + y2) / 2
#     return (ZONE_X <= cx <= ZONE_X + ZONE_W) and (ZONE_Y <= cy <= ZONE_Y + ZONE_H)

# # ==================== Detection Logic ====================
# def detect_and_annotate(frame, confidence_threshold):
#     results = model.predict(frame, imgsz=512, conf=confidence_threshold)[0]
#     annotated = results.plot()
#     boxes = results.boxes
#     names = results.names

#     filtered_labels = []
#     for i, box in enumerate(boxes):
#         coords = box.xyxy[0].cpu().numpy()
#         if is_inside_zone(coords):
#             cls_id = int(box.cls.item())
#             filtered_labels.append(names[cls_id])

#     return annotated, filtered_labels

# # ==================== Shared Logic ====================
# def handle_detections(frame, detected_labels):
#     status_msgs = []
#     detections = []

#     fire = 'fire' in detected_labels
#     smoke = 'smoke' in detected_labels

#     if fire and smoke:
#         status_msgs.append("🔥💨 **Fire + Smoke Detected - Temp: 400°C+**")
#         detections.append(("Fire + Smoke", random.uniform(350, 500)))
#     elif fire:
#         status_msgs.append("🔥 **Fire Detected - Temp: 250-400°C**")
#         detections.append(("Fire", random.uniform(250, 400)))
#     elif smoke:
#         status_msgs.append("💨 **Smoke Detected - Temp: 100-150°C**")
#         detections.append(("Smoke", random.uniform(100, 150)))
#     else:
#         brightness = np.mean(cv2.cvtColor(frame, cv2.COLOR_BGR2GRAY))
#         if brightness > 150:
#             status_msgs.append("🌡️ **Heat Detected - Temp: 60-90°C**")
#             detections.append(("Heat", random.uniform(60, 90)))
#         else:
#             status_msgs.append("✅ **Normal Temperature: 25-35°C**")
#             detections.append(("Normal", random.uniform(25, 35)))

#     return status_msgs, detections

# # ==================== Video Processing ====================
# def process_video(video_file, confidence_threshold):
#     temp_path = tempfile.NamedTemporaryFile(delete=False, suffix=".mp4").name
#     with open(temp_path, "wb") as f:
#         f.write(video_file.read())

#     cap = cv2.VideoCapture(temp_path)
#     frame_placeholder = st.image([], channels="BGR", use_container_width=True)
#     status_placeholder = st.empty()
#     log_table = st.sidebar.empty()
#     log = []
#     frame_count = 0

#     while cap.isOpened():
#         ret, frame = cap.read()
#         if not ret:
#             break

#         frame_count += 1
#         if frame_count % 2 != 0:
#             continue

#         annotated, labels = detect_and_annotate(frame, confidence_threshold)
#         cv2.rectangle(annotated, (ZONE_X, ZONE_Y), (ZONE_X+ZONE_W, ZONE_Y+ZONE_H), (0,255,0), 2)

#         frame_placeholder.image(annotated, channels="BGR", use_container_width=True)
#         messages, detections = handle_detections(frame, labels)
#         status_placeholder.markdown("<br>".join(messages), unsafe_allow_html=True)

#         ts = datetime.now().strftime("%H:%M:%S")
#         for label, temp in detections:
#             log.append({"Time": ts, "Detection": label, "Temperature (°C)": round(temp,1)})

#         log_table.dataframe(pd.DataFrame(log), use_container_width=True)

#     cap.release()
#     os.remove(temp_path)
#     st.success("✅ Video processing complete.")

# # ==================== Webcam ====================
# def process_webcam(confidence_threshold):
#     cap = cv2.VideoCapture(0)
#     frame_placeholder = st.empty()
#     status_placeholder = st.empty()
#     log_table = st.sidebar.empty()
#     log = []
#     frame_count = 0
#     stop = st.button("🛑 Stop Webcam")

#     while cap.isOpened() and not stop:
#         ret, frame = cap.read()
#         if not ret:
#             break

#         frame_count += 1
#         if frame_count % 2 != 0:
#             continue

#         annotated, labels = detect_and_annotate(frame, confidence_threshold)
#         cv2.rectangle(annotated, (ZONE_X, ZONE_Y), (ZONE_X+ZONE_W, ZONE_Y+ZONE_H), (0,255,0), 2)
#         frame_placeholder.image(annotated, channels="BGR", use_container_width=True)

#         messages, detections = handle_detections(frame, labels)
#         status_placeholder.markdown("<br>".join(messages), unsafe_allow_html=True)

#         ts = datetime.now().strftime("%H:%M:%S")
#         for label, temp in detections:
#             log.append({"Time": ts, "Detection": label, "Temperature (°C)": round(temp,1)})

#         log_table.dataframe(pd.DataFrame(log), use_container_width=True)
#         time.sleep(0.05)

#     cap.release()
#     st.success("✅ Webcam stopped.")

# # ==================== UI ====================
# mode = st.selectbox("Select Mode", ["Video Upload", "Webcam"])

# if mode == "Video Upload":
#     uploaded = st.file_uploader("Upload a video", type=["mp4", "avi", "mov"])
#     if uploaded and st.button("▶️ Process Video"):
#         with st.spinner("Processing..."):
#             process_video(uploaded, confidence_threshold)
# else:
#     if st.button("🎥 Start Webcam"):
#         process_webcam(confidence_threshold)

# st.caption("🚧 YOLOv11 + Streamlit | Zone-based Detection Enabled")
















import streamlit as st
import cv2
import tempfile
from ultralytics import YOLO
from PIL import Image
import numpy as np
import time
import os
import random
import pandas as pd
from datetime import datetime

# ==================== Config ====================
MODEL_PATH = "D://agun//NEWFireSmokeDataset_YoloModels//FireSmokeDetection//yolov11m_final2//weights//best.pt"

# Fixed Detection Zone
ZONE_X = 200
ZONE_Y = 100
ZONE_W = 300
ZONE_H = 300

def is_inside_zone(box):
    x1, y1, x2, y2 = box
    cx = (x1 + x2) / 2
    cy = (y1 + y2) / 2
    return ZONE_X <= cx <= ZONE_X + ZONE_W and ZONE_Y <= cy <= ZONE_Y + ZONE_H

@st.cache_resource
def load_model():
    return YOLO(MODEL_PATH)

model = load_model()

st.set_page_config(page_title="🔥 Fire and Smoke Detection", layout="wide")
st.title("🔥 Fire, Smoke & Heat Detection with YOLOv11")
st.write("Upload a video or use webcam to detect fire, smoke, or heated environment with simulated temperatures.")

# Sidebar controls
with st.sidebar:
    st.header("⚙️ Settings")
    confidence_threshold = st.slider("Confidence Threshold", 0.1, 1.0, 0.41, step=0.01)
    st.write(f"Selected Confidence: **{confidence_threshold:.2f}**")
    st.caption("Lower = more detections, Higher = stricter")

def process_frame(frame, confidence_threshold):
    results = model.predict(frame, imgsz=512, conf=confidence_threshold)
    annotated = results[0].plot()
    boxes = results[0].boxes
    names = results[0].names
    classes = boxes.cls.cpu().numpy().astype(int)
    coords = boxes.xyxy.cpu().numpy()

    filtered_labels = []
    for cls_id, box in zip(classes, coords):
        if is_inside_zone(box):
            filtered_labels.append(names[cls_id])

    # Draw the detection zone on the frame
    cv2.rectangle(annotated, (ZONE_X, ZONE_Y), (ZONE_X + ZONE_W, ZONE_Y + ZONE_H), (0, 255, 0), 2)
    return annotated, filtered_labels

def simulate_temperature(detected_labels, frame):
    msgs = []
    logs = []
    fire = 'fire' in detected_labels
    smoke = 'smoke' in detected_labels

    if fire and smoke:
        msgs.append("🔥💨 **Fire + Smoke Detected - Temp: 400°C+**")
        logs.append(("Fire + Smoke", random.uniform(350, 500)))
    elif fire:
        msgs.append("🔥 **Fire Detected - Temp: 250-400°C**")
        logs.append(("Fire", random.uniform(250, 400)))
    elif smoke:
        msgs.append("💨 **Smoke Detected - Temp: 100-150°C**")
        logs.append(("Smoke", random.uniform(100, 150)))
    else:
        avg_brightness = np.mean(cv2.cvtColor(frame, cv2.COLOR_BGR2GRAY))
        if avg_brightness > 150:
            msgs.append("🌡️ **Heat Detected - Temp: 60-90°C**")
            logs.append(("Heat", random.uniform(60, 90)))
        else:
            msgs.append("✅ **Normal Temperature: 25-35°C**")
            logs.append(("Normal", random.uniform(25, 35)))

    return msgs, logs

def process_video(video_file, confidence_threshold):
    temp_path = tempfile.NamedTemporaryFile(delete=False, suffix=".mp4").name
    with open(temp_path, "wb") as f:
        f.write(video_file.read())

    cap = cv2.VideoCapture(temp_path)
    if not cap.isOpened():
        st.error("❌ Could not open video.")
        return

    placeholder = st.image([], channels="BGR", use_container_width=True)
    status = st.empty()
    log_table = st.sidebar.empty()
    detection_log = []

    while cap.isOpened():
        ret, frame = cap.read()
        if not ret:
            break

        annotated, detected_labels = process_frame(frame, confidence_threshold)
        msgs, logs = simulate_temperature(detected_labels, frame)

        placeholder.image(annotated, channels="BGR", use_container_width=True)
        status.markdown("<br>".join(msgs), unsafe_allow_html=True)

        timestamp = datetime.now().strftime("%H:%M:%S")
        for label, temp in logs:
            detection_log.append({"Time": timestamp, "Detection": label, "Temperature (°C)": round(temp, 1)})

        df_log = pd.DataFrame(detection_log)
        log_table.dataframe(df_log, use_container_width=True)

    cap.release()
    os.remove(temp_path)
    st.success("✅ Video processing complete.")

# ==================== UI ====================
mode = st.selectbox("Select Mode", ["Video Upload"])

if mode == "Video Upload":
    video = st.file_uploader("Upload a video", type=["mp4", "avi", "mov"])
    if video is not None:
        st.video(video)
        if st.button("▶️ Process Video"):
            with st.spinner("Processing..."):
                process_video(video, confidence_threshold)

st.caption("🧠 Powered by YOLOv11 + Streamlit + Zone-based detection")

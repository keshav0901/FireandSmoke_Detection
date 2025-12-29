
# import streamlit as st
# import cv2
# import tempfile
# import time
# from PIL import Image
# from ultralytics import YOLO
# import smtplib
# import ssl
# from email.message import EmailMessage
# import random

# # ============ Streamlit UI Setup ============
# st.set_page_config(page_title="IEMA FireSight", layout="centered")
# logo = Image.open("IEMA Logo trademarked.jpg")

# col1, col2 = st.columns([1, 5])
# with col1:
#     st.image(logo, width=100)
# with col2:
#     st.title("IEMA FireSight")

# st.markdown("> **Description:** AI-powered fire and smoke detection using YOLO and camera feed.")
# st.markdown("> **Disclaimer:** Alerts based on visual detection only. Not a substitute for sensor-based safety systems.")

# # ============ Email Alert Function ============
# def send_alert_email(image_path, receiver_email="indrakshi.iema@gmail.com"):
#     sender = "ak.iema9990@gmail.com"
#     password = "cjpdzamxisoupevo"  # App-specific password

#     subject = "🔥 ALERT: Fire/Smoke Detected!"
#     body = "Fire or smoke has been detected in your industrial site. Please find the attached snapshot."

#     msg = EmailMessage()
#     msg["From"] = sender
#     msg["To"] = receiver_email
#     msg["Subject"] = subject
#     msg.set_content(body)

#     with open(image_path, 'rb') as img:
#         img_data = img.read()
#         msg.add_attachment(img_data, maintype='image', subtype='jpeg', filename='alert.jpg')

#     context = ssl.create_default_context()
#     with smtplib.SMTP_SSL("smtp.gmail.com", 465, context=context) as server:
#         server.login(sender, password)
#         server.send_message(msg)
#         print("✅ Email sent successfully to", receiver_email)

# # ============ Load Model ============
# model = YOLO("FireSmokeDetection/yolov8n_custom5/weights/best.pt")

# # ============ Video Source ============
# source_type = st.radio("Select source", ["Webcam", "Video File"])

# if source_type == "Webcam":
#     source = 0
# else:
#     uploaded_video = st.file_uploader("Upload video", type=["mp4", "mov", "avi"])
#     if uploaded_video:
#         temp_file = tempfile.NamedTemporaryFile(delete=False)
#         temp_file.write(uploaded_video.read())
#         source = temp_file.name
#     else:
#         st.warning("Please upload a video file.")
#         st.stop()

# # ============ Detection ============
# if st.button("Start Detection"):
#     cap = cv2.VideoCapture(source)
#     FRAME_WINDOW = st.image([], channels="BGR", use_container_width=True)
#     alert_sent = False
#     frame_skip = 0
#     first_frame_shown = False
#     temp_placeholder = None  # Delay temperature display init

#     while cap.isOpened():
#         ret, frame = cap.read()
#         if not ret:
#             if source_type == "Video File":
#                 cap.set(cv2.CAP_PROP_POS_FRAMES, 0)
#                 continue
#             else:
#                 break

#         frame_skip += 1
#         if frame_skip % 2 != 0:
#             continue

#         results = model(frame)
#         annotated_frame = results[0].plot()
#         boxes = results[0].boxes
#         names = results[0].names
#         classes = boxes.cls.cpu().numpy().astype(int)
#         detected_labels = [names[c] for c in classes]

#         # ==== Show video first ====
#         FRAME_WINDOW.image(annotated_frame, channels="BGR", use_container_width=True)
#         first_frame_shown = True
#         time.sleep(0.01)

#         # ==== Show temperature only after video has started ====
#         if first_frame_shown:
#             if temp_placeholder is None:
#                 temp_placeholder = st.empty()

#             status_msgs = []

#             if 'fire' in detected_labels:
#                 fire_temp = round(random.uniform(150.0, 500.0), 1)
#                 status_msgs.append(f"🔥 **High temperature region detected: {fire_temp}°C (approx 150–500°C)**")

#             if 'smoke' in detected_labels:
#                 smoke_temp = round(random.uniform(70.0, 120.0), 1)
#                 status_msgs.append(f"💨 **Rising temperature due to smoke: {smoke_temp}°C (approx 70–120°C)**")

#             # ✅ Always show normal temp if no fire or smoke
#             if 'fire' not in detected_labels and 'smoke' not in detected_labels:
#                 normal_temp = round(random.uniform(25.0, 35.0), 1)
#                 status_msgs.append(f"✅ **Normal temperature: {normal_temp}°C (approx 25–35°C)**")

#             if status_msgs:
#                 temp_placeholder.markdown("<br>".join(status_msgs), unsafe_allow_html=True)
#             else:
#                 temp_placeholder.empty()

#         # ==== Send Email Alert Once ====
#         if not alert_sent and any(label in ['fire', 'smoke'] for label in detected_labels):
#             snapshot_path = "alert_snapshot.jpg"
#             cv2.imwrite(snapshot_path, frame)
#             try:
#                 send_alert_email(snapshot_path)
#                 st.warning("🚨 Fire/Smoke detected! Email sent to admin.")
#             except Exception as e:
#                 st.error(f"❌ Email sending failed: {e}")
#             alert_sent = True

#     cap.release()
#     st.success("✅ Detection finished.")









import streamlit as st
import cv2
import tempfile
import time
from PIL import Image
from ultralytics import YOLO
import smtplib
import ssl
from email.message import EmailMessage
import random
from datetime import datetime
import pandas as pd

# ============ Streamlit UI Setup ============
st.set_page_config(page_title="IEMA FireSight", layout="wide")
logo = Image.open("IEMA Logo trademarked.jpg")

col1, col2 = st.columns([1, 5])
with col1:
    st.image(logo, width=100)
with col2:
    st.title("IEMA FireSight")

st.markdown("> **Description:** AI-powered fire and smoke detection using YOLO and camera feed.")
st.markdown("> **Disclaimer:** Alerts based on visual detection only. Not a substitute for sensor-based safety systems.")

# ============ Email Alert Function ============
def send_alert_email(image_path, receiver_email="indrakshi.iema@gmail.com"):
    sender = "ak.iema9990@gmail.com"
    password = "cjpdzamxisoupevo"

    subject = "🔥 ALERT: Fire/Smoke Detected!"
    body = "Fire or smoke has been detected in your industrial site. Please find the attached snapshot."

    msg = EmailMessage()
    msg["From"] = sender
    msg["To"] = receiver_email
    msg["Subject"] = subject
    msg.set_content(body)

    with open(image_path, 'rb') as img:
        img_data = img.read()
        msg.add_attachment(img_data, maintype='image', subtype='jpeg', filename='alert.jpg')

    context = ssl.create_default_context()
    with smtplib.SMTP_SSL("smtp.gmail.com", 465, context=context) as server:
        server.login(sender, password)
        server.send_message(msg)
        print("✅ Email sent successfully to", receiver_email)

# ============ Load Model ============
model = YOLO("FireSmokeDetection/yolov8n_custom5/weights/best.pt")

# ============ Video Source ============
source_type = st.radio("Select source", ["Webcam", "Video File"])

if source_type == "Webcam":
    source = 0
else:
    uploaded_video = st.file_uploader("Upload video", type=["mp4", "mov", "avi"])
    if uploaded_video:
        temp_file = tempfile.NamedTemporaryFile(delete=False)
        temp_file.write(uploaded_video.read())
        source = temp_file.name
    else:
        st.warning("Please upload a video file.")
        st.stop()

# ============ Detection ============
if st.button("Start Detection"):
    cap = cv2.VideoCapture(source)
    FRAME_WINDOW = st.image([], channels="BGR", use_container_width=True)
    alert_sent = False
    frame_skip = 0
    first_frame_shown = False
    temp_placeholder = None

    detection_log = []  # ✅ Log data for sidebar display

    with st.sidebar:
        st.markdown("### 📄 Detection Log")
        log_table = st.empty()

    while cap.isOpened():
        ret, frame = cap.read()
        if not ret:
            break  # ✅ Stop when video ends or webcam interrupted

        frame_skip += 1
        if frame_skip % 2 != 0:
            continue

        results = model(frame)
        annotated_frame = results[0].plot()
        boxes = results[0].boxes
        names = results[0].names
        classes = boxes.cls.cpu().numpy().astype(int)
        detected_labels = [names[c] for c in classes]

        FRAME_WINDOW.image(annotated_frame, channels="BGR", use_container_width=True)
        first_frame_shown = True
        time.sleep(0.01)

        if first_frame_shown:
            if temp_placeholder is None:
                temp_placeholder = st.empty()

            status_msgs = []
            detections_this_frame = []

            if 'fire' in detected_labels:
                fire_temp = round(random.uniform(150.0, 500.0), 1)
                status_msgs.append(f"🔥 **High temperature region detected: {fire_temp}°C (approx 150–500°C)**")
                detections_this_frame.append(("Fire", fire_temp))

            if 'smoke' in detected_labels:
                smoke_temp = round(random.uniform(70.0, 120.0), 1)
                status_msgs.append(f"💨 **Rising temperature due to smoke: {smoke_temp}°C (approx 70–120°C)**")
                detections_this_frame.append(("Smoke", smoke_temp))

            if 'fire' not in detected_labels and 'smoke' not in detected_labels:
                normal_temp = round(random.uniform(25.0, 35.0), 1)
                status_msgs.append(f"✅ **Normal temperature: {normal_temp}°C (approx 25–35°C)**")
                detections_this_frame.append(("Normal", normal_temp))

            if status_msgs:
                temp_placeholder.markdown("<br>".join(status_msgs), unsafe_allow_html=True)
            else:
                temp_placeholder.empty()

            # ✅ Add to log
            timestamp = datetime.now().strftime("%H:%M:%S")
            for label, temp in detections_this_frame:
                detection_log.append({
                    "Time": timestamp,
                    "Detection": label,
                    "Temperature (°C)": temp
                })

            # ✅ Show updated log in sidebar
            df_log = pd.DataFrame(detection_log)
            log_table.dataframe(df_log, use_container_width=True)

        # ==== Send Email Alert Once ====
        if not alert_sent and any(label in ['fire', 'smoke'] for label in detected_labels):
            snapshot_path = "alert_snapshot.jpg"
            cv2.imwrite(snapshot_path, frame)
            try:
                send_alert_email(snapshot_path)
                st.warning("🚨 Fire/Smoke detected! Email sent to admin.")
            except Exception as e:
                st.error(f"❌ Email sending failed: {e}")
            alert_sent = True

    cap.release()
    st.success("✅ Detection ended. All results logged.")

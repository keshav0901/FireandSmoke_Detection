# import streamlit as st
# import cv2
# import tempfile
# import time
# from PIL import Image
# from ultralytics import YOLO
# import smtplib
# import ssl
# from email.message import EmailMessage

# # =================== Streamlit UI =====================
# st.set_page_config(page_title="IEMA FireSight", layout="centered")
# logo = Image.open("IEMA Logo trademarked.jpg")

# col1, col2 = st.columns([1, 5])
# with col1:
#     st.image(logo, width=100)
# with col2:
#     st.title("IEMA FireSight")

# st.markdown("> **Description:** AI-powered fire and smoke detection using YOLO and camera feed.")
# st.markdown("> **Disclaimer:** Alerts based on visual detection only. Not a substitute for sensor-based safety systems.")

# # =================== Email Alert Function =====================
# def send_alert_email(image_path, receiver_email="indrakshi.iema@gmail.com"):
#     sender = "ak.iema9990@gmail.com"
#     password = "cjpd zamx isou pevo"  # Use App Password if 2FA is on

#     subject = "ALERT: Fire/Smoke Detected!"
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
#         print("Email sent successfully to", receiver_email)

# # =================== Load Model =====================
# model = YOLO("FireSmokeDetection/yolov8n_custom5/weights/best.pt")

# # =================== Video Source =====================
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

# # =================== Detection =====================
# if st.button("Start Detection"):
#     cap = cv2.VideoCapture(source)
#     FRAME_WINDOW = st.image([], channels="BGR", use_container_width=True)
#     temp_placeholder = st.empty()
#     alert_sent = False
#     frame_skip = 0

#     while cap.isOpened():
#         ret, frame = cap.read()
#         if not ret:
#             if source_type == "Video File":
#                 cap.set(cv2.CAP_PROP_POS_FRAMES, 0)  # loop video
#                 continue
#             else:
#                 break

#         frame_skip += 1
#         if frame_skip % 2 != 0:
#             continue  # skip every other frame to reduce load

#         results = model(frame)
#         annotated_frame = results[0].plot()
#         boxes = results[0].boxes
#         names = results[0].names
#         classes = boxes.cls.cpu().numpy().astype(int)
#         detected_labels = [names[c] for c in classes]

#         # ==== Visual-based Temperature Status ====
#         if 'fire' in detected_labels:
#             temp_placeholder.markdown("🔥 **High temperature region detected (approx > 150°C)**", unsafe_allow_html=True)
#         elif 'smoke' in detected_labels:
#             temp_placeholder.markdown("💨 **Rising temperature likely due to smoke (approx 70–120°C)**", unsafe_allow_html=True)
#         else:
#             temp_placeholder.markdown("✅ **Normal temperature range: 25–35°C**", unsafe_allow_html=True)

#         # ==== Send Email Alert Once ====
#         if not alert_sent and any(label in ['fire', 'smoke'] for label in detected_labels):
#             snapshot_path = "alert_snapshot.jpg"
#             cv2.imwrite(snapshot_path, frame)
#             try:
#                 send_alert_email(snapshot_path)
#                 st.warning("🚨 Fire/Smoke detected! Email sent to admin.")
#             except Exception as e:
#                 st.error(f"Email sending failed: {e}")
#             alert_sent = True

#         # ==== Show Frame ====
#         FRAME_WINDOW.image(annotated_frame, channels="BGR", use_container_width=True)
#         time.sleep(0.01)

#     cap.release()
#     st.success("Detection finished.")













import streamlit as st
import cv2
import tempfile
import time
from PIL import Image
from ultralytics import YOLO
import smtplib
import ssl
from email.message import EmailMessage

# ============ Streamlit UI Setup ============
st.set_page_config(page_title="IEMA FireSight", layout="centered")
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
    password = "cjpdzamxisoupevo"  # ✅ Remove spaces, 16-char app password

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
    temp_placeholder = st.empty()
    alert_sent = False
    frame_skip = 0

    while cap.isOpened():
        ret, frame = cap.read()
        if not ret:
            if source_type == "Video File":
                cap.set(cv2.CAP_PROP_POS_FRAMES, 0)  # loop the video
                continue
            else:
                break

        frame_skip += 1
        if frame_skip % 2 != 0:
            continue  # skip every alternate frame for performance

        results = model(frame)
        annotated_frame = results[0].plot()
        boxes = results[0].boxes
        names = results[0].names
        classes = boxes.cls.cpu().numpy().astype(int)
        detected_labels = [names[c] for c in classes]

        # ==== Visual-based Temperature Status ====
        if 'fire' in detected_labels:
            temp_placeholder.markdown("🔥 **High temperature region detected (approx > 150°C)**", unsafe_allow_html=True)
        elif 'smoke' in detected_labels:
            temp_placeholder.markdown("💨 **Rising temperature likely due to smoke (approx 70–120°C)**", unsafe_allow_html=True)
        else:
            temp_placeholder.markdown("✅ **Normal temperature range: 25–35°C**", unsafe_allow_html=True)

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

        # ==== Show Annotated Frame ====
        FRAME_WINDOW.image(annotated_frame, channels="BGR", use_container_width=True)
        time.sleep(0.01)

    cap.release()
    st.success("✅ Detection finished.")
















# import streamlit as st
# import cv2
# import tempfile
# import time
# import os
# from PIL import Image
# from ultralytics import YOLO
# import smtplib, ssl
# from email.message import EmailMessage
# from datetime import datetime
# import shutil

# # =================== Streamlit UI =====================
# st.set_page_config(page_title="IEMA FireSight", layout="centered")
# logo = Image.open("IEMA Logo trademarked.jpg")

# col1, col2 = st.columns([1, 5])
# with col1:
#     st.image(logo, width=100)
# with col2:
#     st.markdown("<h1 style='margin-top: 10px;'>IEMA FireSight</h1>", unsafe_allow_html=True)

# st.markdown("**Description:** AI-powered fire and smoke detection using YOLO and camera feed.")
# st.markdown("**Disclaimer:** Alerts based on visual detection only. Not a substitute for sensor-based safety systems.")

# # =================== Email Alert Function =====================
# def send_alert_email(video_path, receiver_email="indrakshi.iema@gmail.com"):
#     sender = "ak.iema9990@gmail.com"
#     password = "cjpd zamx isou pevo"  # Replace with your App Password

#     subject = "🔥 ALERT: Fire/Smoke Detected!"
#     body = "Fire or smoke has been detected. Please find the alert video attached."

#     msg = EmailMessage()
#     msg["From"] = sender
#     msg["To"] = receiver_email
#     msg["Subject"] = subject
#     msg.set_content(body)

#     with open(video_path, 'rb') as f:
#         msg.add_attachment(f.read(), maintype='video', subtype='mp4', filename='alert_video.mp4')

#     context = ssl.create_default_context()
#     with smtplib.SMTP_SSL("smtp.gmail.com", 465, context=context) as server:
#         server.login(sender, password)
#         server.send_message(msg)

# # =================== Load Model =====================
# model = YOLO("FireSmokeDetection/yolov8n_custom5/weights/best.pt")  # Your trained model

# # =================== Video Source =====================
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

# # =================== Detection =====================
# if st.button("Start Detection"):
#     cap = cv2.VideoCapture(source)
#     FRAME_WINDOW = st.image([], channels="BGR", use_container_width=True)
#     temp_placeholder = None
#     alert_sent = False
#     frame_count = 0
#     fire_detected_frame = None
#     video_frames = []
#     video_writer = None

#     width = int(cap.get(cv2.CAP_PROP_FRAME_WIDTH))
#     height = int(cap.get(cv2.CAP_PROP_FRAME_HEIGHT))
#     fps = cap.get(cv2.CAP_PROP_FPS) or 10.0

#     fourcc = cv2.VideoWriter_fourcc(*'mp4v')
#     snapshot_video_path = "alert_snapshot_video.mp4"
#     video_writer = cv2.VideoWriter(snapshot_video_path, fourcc, fps, (width, height))

#     st.warning("Detection started...")

#     while cap.isOpened():
#         ret, frame = cap.read()
#         if not ret:
#             break  # End of video or camera error

#         results = model(frame)
#         annotated_frame = results[0].plot()
#         boxes = results[0].boxes
#         names = results[0].names
#         classes = boxes.cls.cpu().numpy().astype(int)
#         detected_labels = [names[c] for c in classes]

#         # Init placeholder only after first valid frame
#         if temp_placeholder is None:
#             temp_placeholder = st.empty()

#         # ==== Show temperature based on detections ====
#         if 'fire' in detected_labels:
#             temp_placeholder.markdown("🔥 **High temperature detected (~150–250°C)**", unsafe_allow_html=True)
#         elif 'smoke' in detected_labels:
#             temp_placeholder.markdown("💨 **Moderate temperature likely due to smoke (~80–120°C)**", unsafe_allow_html=True)
#         else:
#             temp_placeholder.markdown("✅ **Normal temperature range: 25–35°C**", unsafe_allow_html=True)

#         # ==== Send Email Alert Once with snapshot video ====
#         if not alert_sent and any(label in ['fire', 'smoke'] for label in detected_labels):
#             fire_detected_frame = frame_count
#             alert_sent = True
#             st.error("🚨 Fire/Smoke detected! Alert video will be sent.")

#         # Record video frames for alert snapshot
#         if alert_sent:
#             if frame_count >= fire_detected_frame - 30 and frame_count <= fire_detected_frame + 30:
#                 video_writer.write(frame)

#         # ==== Show Frame ====
#         FRAME_WINDOW.image(annotated_frame, channels="BGR", use_container_width=True)
#         time.sleep(0.01)
#         frame_count += 1

#     cap.release()
#     if video_writer:
#         video_writer.release()

#     # Email the snapshot video after processing
#     if alert_sent:
#         try:
#             send_alert_email(snapshot_video_path)
#             st.success("📩 Alert video emailed successfully.")
#         except Exception as e:
#             st.error(f"❌ Email sending failed: {e}")

#     st.success("✅ Detection completed.")

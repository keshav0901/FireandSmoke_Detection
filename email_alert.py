# # # email_alert.py
# # import smtplib
# # import ssl
# # from email.message import EmailMessage

# # def send_alert_email(image_path, receiver_email="indrakshi.iema@gmail.com"):
# #     sender = "ak.iema9990@gmail.com"
# #     password = "cjpd zamx isou pevo"  # Use App Password if 2FA is on

# #     subject = "ALERT: Fire/Smoke Detected!"
# #     body = "Fire or smoke has been detected in your industrial site. Please find the attached snapshot."

# #     msg = EmailMessage()
# #     msg["From"] = sender
# #     msg["To"] = receiver_email
# #     msg["Subject"] = subject
# #     msg.set_content(body)

# #     with open(image_path, 'rb') as img:
# #         img_data = img.read()
# #         msg.add_attachment(img_data, maintype='image', subtype='jpeg', filename='alert.jpg')

# #     context = ssl.create_default_context()
# #     with smtplib.SMTP_SSL("smtp.gmail.com", 465, context=context) as server:
# #         server.login(sender, password)
# #         server.send_message(msg)
# #         print("Email sent successfully to", receiver_email)
# # if __name__ == "__main__":
# #     send_alert_email("alert_snapshot.jpg")  # Replace with actual image path









import streamlit as st
import cv2
import tempfile
import time
from PIL import Image
from ultralytics import YOLO
import os
import pandas as pd
import random
from datetime import datetime
import smtplib
import ssl
# from email.message import EmailMessage
from email.message import EmailMessage

# ------------------- EMAIL ALERT FUNCTION -----------------------
def send_alert_email(image_path, receiver_email="indrakshi.iema@gmail.com"):
    sender = "ak.iema9990@gmail.com"
    password = "cjpd zamx isou pevo"  # Use your Gmail App Password

    subject = "🔥 ALERT: Fire/Smoke Detected!"
    body = "Fire or smoke has been detected. Please find the attached snapshot."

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
        print("✅ Email sent to", receiver_email)

# ------------------- LOG FUNCTION -------------------------------
def log_alert_to_csv(label):
    now = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    row = pd.DataFrame([[label, now]], columns=["Label", "Timestamp"])
    if not os.path.exists("alert_log.csv"):
        row.to_csv("alert_log.csv", index=False)
    else:
        row.to_csv("alert_log.csv", mode="a", header=False, index=False)

# ------------------- TEMPERATURE SIMULATION ---------------------
def overlay_temperature(frame):
    temperature = round(random.uniform(75.0, 120.0), 1)
    text = f"Pipeline Temp: {temperature}°C"
    cv2.putText(frame, text, (10, 30), cv2.FONT_HERSHEY_SIMPLEX, 1.0, (0, 0, 255), 2)
    return frame

# ------------------- STREAMLIT UI -------------------------------
st.set_page_config(page_title="IEMA FireSight", layout="centered")
logo = Image.open("IEMA Logo trademarked.jpg")

col1, col2 = st.columns([1, 5])
with col1:
    st.image(logo, width=100)
with col2:
    st.title("IEMA FireSight")

st.markdown("> **Description:** AI-powered fire and smoke detection using YOLO and camera feed.")
st.markdown("> **Disclaimer:** Alerts based on visual detection only. Not a substitute for sensor-based safety systems.")

# ------------------- MODEL LOADING ------------------------------
model_path = "FireSmokeDetection/yolov8n_custom5/weights/best.pt"
model = YOLO(model_path)

# ------------------- SOURCE SELECTION ---------------------------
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

# ------------------- ALERT HISTORY TABLE ------------------------
if os.path.exists("alert_log.csv"):
    st.subheader("📊 Recent Alerts")
    df_log = pd.read_csv("alert_log.csv")
    st.dataframe(df_log.tail(10), use_container_width=True)

# ------------------- DETECTION SECTION --------------------------
if st.button("Start Detection"):
    cap = cv2.VideoCapture(source)
    FRAME_WINDOW = st.image([], channels="BGR", use_container_width=True)
    alert_sent = False

    while cap.isOpened():
        ret, frame = cap.read()
        if not ret:
            st.warning("Camera disconnected or video ended.")
            break

        results = model(frame)
        annotated_frame = results[0].plot()
        boxes = results[0].boxes
        names = results[0].names
        classes = boxes.cls.cpu().numpy().astype(int)
        detected_labels = [names[c] for c in classes]

        # Overlay temperature
        annotated_frame = overlay_temperature(annotated_frame)

        # Fire/Smoke Alert
        if not alert_sent and any(label in ['fire', 'smoke'] for label in detected_labels):
            snapshot_path = "alert_snapshot.jpg"
            cv2.imwrite(snapshot_path, frame)
            send_alert_email(snapshot_path)

            for label in detected_labels:
                if label in ['fire', 'smoke']:
                    log_alert_to_csv(label)

            alert_sent = True
            st.warning("🔥 Fire/Smoke detected! Email sent & alert logged.")

        FRAME_WINDOW.image(annotated_frame, channels="BGR", use_container_width=True)
        time.sleep(0.01)

    cap.release()
    st.success("✅ Detection finished.")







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
#     password = "your_app_password_here"  # 🔐 Replace with actual 16-character App Password

#     subject = "🔥 ALERT: Fire/Smoke Detected!"
#     body = "Fire or smoke has been detected. Please check the attached snapshot."

#     msg = EmailMessage()
#     msg["From"] = sender
#     msg["To"] = receiver_email
#     msg["Subject"] = subject
#     msg.set_content(body)

#     with open(image_path, 'rb') as img:
#         msg.add_attachment(img.read(), maintype='image', subtype='jpeg', filename='alert.jpg')

#     context = ssl.create_default_context()
#     with smtplib.SMTP_SSL("smtp.gmail.com", 465, context=context) as server:
#         server.login(sender, password)
#         server.send_message(msg)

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


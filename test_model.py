import streamlit as st
import cv2
import tempfile
import os
from ultralytics import YOLO
import sqlite3
import time
from datetime import datetime

# ============================================
# 🧱 STEP 1: CREATE / INITIALIZE DATABASE
# ============================================
def init_db():
    conn = sqlite3.connect("fire_smoke_logs.db")
    c = conn.cursor()

    # Create tables for different detections
    c.execute("""CREATE TABLE IF NOT EXISTS fire_logs (
                    id INTEGER PRIMARY KEY AUTOINCREMENT,
                    timestamp TEXT,
                    frame_time REAL
                )""")
    c.execute("""CREATE TABLE IF NOT EXISTS smoke_logs (
                    id INTEGER PRIMARY KEY AUTOINCREMENT,
                    timestamp TEXT,
                    frame_time REAL
                )""")
    c.execute("""CREATE TABLE IF NOT EXISTS unknown_logs (
                    id INTEGER PRIMARY KEY AUTOINCREMENT,
                    timestamp TEXT,
                    frame_time REAL
                )""")
    conn.commit()
    conn.close()

init_db()  # ✅ Create DB and tables before model loads

# ============================================
# 🚀 STEP 2: LOAD YOLO MODEL
# ============================================
MODEL_PATH = "D:/agun/NEWFireSmokeDataset_YoloModels/FireSmokeDetection/yolov11m_final2/weights/best.pt"

@st.cache_resource
def load_model():
    return YOLO(MODEL_PATH)

model = load_model()

st.title("🔥 Fire & Smoke Detection - YOLOv11m")
st.sidebar.header("Choose Input Source")

input_source = st.sidebar.radio("Select input type", ("📁 Upload Video", "🎥 Use Webcam"))

# ============================================
# 🕒 STEP 3: LOGGING SYSTEM
# ============================================
last_log_time = 0

def log_detection(label):
    global last_log_time
    current_time = time.time()
    # Log only every 30 seconds
    if current_time - last_log_time >= 30:
        conn = sqlite3.connect("fire_smoke_logs.db")
        c = conn.cursor()
        timestamp = datetime.now().strftime("%Y-%m-%d %H:%M:%S")

        if label.lower() == "fire":
            c.execute("INSERT INTO fire_logs (timestamp, frame_time) VALUES (?, ?)", (timestamp, current_time))
        elif label.lower() == "smoke":
            c.execute("INSERT INTO smoke_logs (timestamp, frame_time) VALUES (?, ?)", (timestamp, current_time))
        else:
            c.execute("INSERT INTO unknown_logs (timestamp, frame_time) VALUES (?, ?)", (timestamp, current_time))

        conn.commit()
        conn.close()
        last_log_time = current_time

# ============================================
# 🔍 STEP 4: DETECTION FUNCTION
# ============================================
# def detect_and_display(frame):
#     results = model.predict(frame, imgsz=640, conf=0.5)
#     annotated_frame = results[0].plot()

#     # ✅ Log detections every 30s
#     if len(results[0].boxes) > 0:
#         for box in results[0].boxes:
#             cls_id = int(box.cls[0])
#             label = model.names[cls_id]
#             log_detection(label)

#     return annotated_frame
def detect_and_display(frame):
    results = model.predict(frame, imgsz=640, conf=0.5)
    annotated_frame = results[0].plot()

    # ✅ Log detections every 30s
    if len(results[0].boxes) > 0:
        for box in results[0].boxes:
            try:
                cls_id = int(box.cls.cpu().numpy()[0])  # fixed tensor access
                label = model.names[cls_id]
                log_detection(label)
            except Exception as e:
                st.warning(f"Logging error: {e}")

    return annotated_frame

# ============================================
# 📁 STEP 5: VIDEO UPLOAD MODE
# ============================================
if input_source == "📁 Upload Video":
    uploaded_file = st.file_uploader("Upload a video file", type=["mp4", "avi", "mov"])

    if uploaded_file is not None:
        tfile = tempfile.NamedTemporaryFile(delete=False)
        tfile.write(uploaded_file.read())
        tfile.close()

        cap = cv2.VideoCapture(tfile.name)
        stframe = st.empty()

        while cap.isOpened():
            ret, frame = cap.read()
            if not ret:
                break

            annotated_frame = detect_and_display(frame)
            stframe.image(annotated_frame, channels="BGR", use_container_width=True)

        cap.release()
        del cap
        try:
            os.unlink(tfile.name)
        except Exception as e:
            st.warning(f"⚠️ Could not delete temp file: {e}")

        st.success("✅ Video processing complete.")

# ============================================
# 🎥 STEP 6: WEBCAM MODE
# ============================================
elif input_source == "🎥 Use Webcam":
    stframe = st.empty()
    run_webcam = st.checkbox("Start Webcam")

    if run_webcam:
        cap = cv2.VideoCapture(0)

        while cap.isOpened():
            ret, frame = cap.read()
            if not ret:
                st.error("⚠️ Failed to read from webcam.")
                break

            annotated_frame = detect_and_display(frame)
            stframe.image(annotated_frame, channels="BGR", use_container_width=True)

        cap.release()
        st.info("📷 Webcam stream ended.")


# # # import streamlit as st
# # # import cv2
# # # import tempfile
# # # import time
# # # from PIL import Image
# # # from ultralytics import YOLO
# # # import os

# # # #  Import the email function
# # # from email_alert import send_alert_email

# # # # Streamlit UI setup
# # # st.set_page_config(page_title=" IEMA FireSight", layout="centered")
# # # logo = Image.open("IEMA Logo trademarked.jpg")

# # # col1, col2 = st.columns([1, 5])
# # # with col1:
# # #     st.image(logo, width=100)
# # # with col2:
# # #     st.title("IEMA FireSight")

# # # st.markdown("> **Description:** AI-powered fire and smoke detection using YOLO and camera feed.")
# # # st.markdown("> **Disclaimer:** Alerts based on visual detection only. Not a substitute for sensor-based safety systems.")

# # # # Load YOLOv8/YOLOv11 model

# # # model_path = "FireSmokeDetection/yolov8n_custom5/weights/best.pt"
# # # model = YOLO(model_path)  # or yolov11s.pt

# # # # Select video source
# # # source_type = st.radio("Select source", ["Webcam", "Video File"])

# # # if source_type == "Webcam":
# # #     source = 0
# # # else:
# # #     uploaded_video = st.file_uploader("Upload video", type=["mp4", "mov", "avi"])
# # #     if uploaded_video:
# # #         temp_file = tempfile.NamedTemporaryFile(delete=False)
# # #         temp_file.write(uploaded_video.read())
# # #         source = temp_file.name
# # #     else:
# # #         st.warning("Please upload a video file.")
# # #         st.stop()

# # # # Start detection
# # # if st.button("Start Detection"):
# # #     cap = cv2.VideoCapture(source)
# # #     FRAME_WINDOW = st.image([], channels="BGR", use_container_width=True)
# # #     alert_sent = False

# # #     while cap.isOpened():
# # #         ret, frame = cap.read()
# # #         if not ret:
# # #             st.warning("Camera disconnected or video ended.")
# # #             break

# # #         results = model(frame)
# # #         annotated_frame = results[0].plot()
# # #         boxes = results[0].boxes
# # #         names = results[0].names
# # #         classes = boxes.cls.cpu().numpy().astype(int)
# # #         detected_labels = [names[c] for c in classes]

# # #         if not alert_sent and any(label in ['fire', 'smoke'] for label in detected_labels):
# # #             snapshot_path = "alert_snapshot.jpg"
# # #             cv2.imwrite(snapshot_path, frame)
# # #             send_alert_email(snapshot_path)  #  Calling external file function
# # #             alert_sent = True
# # #             st.warning("Fire/Smoke detected! Email sent to admin.")

# # #         FRAME_WINDOW.image(annotated_frame, channels="BGR", use_container_width=True)
# # #         time.sleep(0.01)

# # #     cap.release()
# # #     st.success("Detection finished.")






















# # # # import streamlit as st
# # # # import cv2
# # # # from ultralytics import YOLO
# # # # import tempfile
# # # # import time
# # # # from PIL import Image




# # # # logo = Image.open("IEMA Logo trademarked.jpg")

# # # # # Display logo and title side by side
# # # # col1, col2 = st.columns([1, 5])
# # # # with col1:
# # # #     st.image(logo, width=100)
# # # # # with col2:
# # # # #     st.markdown("<h1 style='margin-top: 20px;'>h1> Real-Time Fire & Smoke Detection</", unsafe_allow_html=True)



# # # # st.set_page_config(page_title=" IEMA FireSight", layout="centered")
# # # # st.title("IEMA FireSight")


# # # # st.markdown("""
# # # # > **Description:** A Fire & Smoke Detection System designed to detect fire, smoke, and high-pressure steam leaks in complex industrial environments. Using high-resolution camera surveillance, the system continuously monitors critical areas and intelligently identifies any visual signs of danger
# # # # """)


# # # # st.markdown("""
# # # # > **Disclaimer:** This system uses AI-based visual analysis to detect signs of fire and smoke in real-time from camera footage.  
# # # # > It does not measure actual temperature or gas levels and should be used as a supplementary safety tool alongside standard industrial monitoring systems.
# # # # """)




# # # # # Load YOLOv8 trained model
# # # # model_path = "FireSmokeDetection/yolo11n_custom/weights/best.pt"
# # # # model = YOLO(model_path)

# # # # # Select source type
# # # # source_type = st.radio("Select source", ["Webcam", "Video File"])

# # # # # Set source
# # # # if source_type == "Webcam":
# # # #     source = 0
# # # # else:
# # # #     uploaded_video = st.file_uploader("Upload video", type=["mp4", "mov", "avi"])
# # # #     if uploaded_video:
# # # #         temp_file = tempfile.NamedTemporaryFile(delete=False)
# # # #         temp_file.write(uploaded_video.read())
# # # #         source = temp_file.name
# # # #     else:
# # # #         st.warning("Please upload a video file.")
# # # #         st.stop()

# # # # # Start detection when "Start" is clicked
# # # # if st.button("Start Detection"):
# # # #     cap = cv2.VideoCapture(source)
# # # #     FRAME_WINDOW = st.image([], channels="BGR", use_container_width=True)

# # # #     stframe = st.empty()

# # # #     while cap.isOpened():
# # # #         ret, frame = cap.read()
# # # #         if not ret:
# # # #             st.warning("Camera disconnected or video ended.")
# # # #             break

# # # #         # YOLO prediction
# # # #         results = model(frame)
# # # #         annotated_frame = results[0].plot()

# # # #         # Show in Streamlit
# # # #         FRAME_WINDOW.image(annotated_frame, channels="BGR", use_container_width=True)

# # # #         # Exit on key 'q' (not required in Streamlit loop)
# # # #         time.sleep(0.01)

# # # #     cap.release()
# # # #     st.success("Detection finished.")













# # import streamlit as st
# # import cv2
# # from ultralytics import YOLO
# # import tempfile
# # import time

# # st.set_page_config(page_title="🔥 Fire & Smoke Detector", layout="centered")
# # st.title("🔥 Real-Time Fire & Smoke Detection")

# # # Load YOLO model
# # model_path = "FireSmokeDetection/yolov11_custom4"
# # model = YOLO(model_path)

# # # Select source type
# # source_type = st.radio("Select source", ["Webcam", "Video File"])

# # # Set source
# # if source_type == "Webcam":
# #     source = 0
# # else:
# #     uploaded_video = st.file_uploader("Upload video", type=["mp4", "mov", "avi"])
# #     if uploaded_video:
# #         temp_file = tempfile.NamedTemporaryFile(delete=False)
# #         temp_file.write(uploaded_video.read())
# #         source = temp_file.name
# #     else:
# #         st.warning("Please upload a video file.")
# #         st.stop()

# # # Alarm zone (sidebar or main view)
# # alarm_placeholder = st.empty()

# # # Start detection
# # if st.button("Start Detection"):
# #     cap = cv2.VideoCapture(source)
# #     FRAME_WINDOW = st.image([], channels="BGR", use_container_width=True)

# #     stframe = st.empty()

# #     while cap.isOpened():
# #         ret, frame = cap.read()
# #         if not ret:
# #             st.warning("Camera disconnected or video ended.")
# #             break

# #         # Predict
# #         results = model(frame)
# #         annotated_frame = results[0].plot()

# #         # Reset alarm message
# #         alarm_triggered = False
# #         fire_detected = False
# #         smoke_detected = False

# #         # 🔍 Check each detected class
# #         for box in results[0].boxes:
# #             cls_id = int(box.cls[0].item())
# #             class_name = results[0].names[cls_id]

# #             if class_name.lower() in ["fire", "smoke"]:
# #                 alarm_triggered = True
# #                 if class_name == "fire":
# #                     fire_detected = True
# #                 elif class_name == "smoke":
# #                     smoke_detected = True

# #         # 🔔 Trigger alarm visually
# #         if alarm_triggered:
# #             msg = "⚠️ "
# #             if fire_detected:
# #                 msg += "Fire detected! "
# #             if smoke_detected:
# #                 msg += "Smoke detected!"

# #             alarm_placeholder.warning(msg)
# #         else:
# #             alarm_placeholder.empty()  # No fire/smoke → clear alert

# #         # Show video frame
# #         FRAME_WINDOW.image(annotated_frame, channels="BGR", use_container_width=True)

# #         time.sleep(0.01)

# #     cap.release()
# #     st.success("Detection finished.")














# # # # from ultralytics import YOLO
# # # # import cv2
# # # # import streamlit as st
# # # # import time

# # # # st.set_page_config(page_title="🌡️ AI Pipeline Heat Sensor", layout="centered")
# # # # st.title("🌡️ AI-Based Temperature & Fire Risk Detection")

# # # # model = YOLO("FireSmokeDetection/yolov8n_custom4/weights/best.pt")
# # # # source = 0  # webcam
# # # # cap = cv2.VideoCapture(source)
# # # # FRAME_WINDOW = st.image([], channels="BGR", use_container_width=True)
# # # # heat_placeholder = st.empty()

# # # # while cap.isOpened():
# # # #     ret, frame = cap.read()
# # # #     if not ret:
# # # #         break

# # # #     results = model(frame)
# # # #     annotated = results[0].plot()

# # # #     # Virtual heat flags
# # # #     fire = False
# # # #     steam = False
# # # #     other = False

# # # #     for box in results[0].boxes:
# # # #         cls_id = int(box.cls[0].item())
# # # #         label = results[0].names[cls_id].lower()

# # # #         if label == "fire":
# # # #             fire = True
# # # #         elif label == "smoke":
# # # #             steam = True
# # # #         elif label == "other":
# # # #             other = True

# # # #     # Virtual sensor decision logic
# # # #     if fire and steam:
# # # #         heat_placeholder.error("🔥🔥 HIGH TEMPERATURE & STEAM DETECTED — FIRE RISK!")
# # # #     elif fire:
# # # #         heat_placeholder.warning("🔥 Pipeline extremely hot! Possible ignition.")
# # # #     elif steam:
# # # #         heat_placeholder.info("💨 Steam leak detected — check for pressure buildup.")
# # # #     else:
# # # #         heat_placeholder.success("✅ Temperature & pipeline normal")

# # # #     FRAME_WINDOW.image(annotated, channels="BGR", use_container_width=True)
# # # #     time.sleep(0.01)

# # # # cap.release()



















# # import streamlit as st
# # from ultralytics import YOLO
# # from PIL import Image
# # import cv2
# # import numpy as np
# # import os

# # # Set page configuration
# # st.set_page_config(page_title="Fire and Smoke Detection", layout="wide")

# # # Title and description
# # st.title("Fire and Smoke Detection with YOLOv11")
# # st.write("Upload an image to detect fire, smoke, or other objects using the trained YOLOv11 model.")

# # # Load the trained YOLOv11 model
# # @st.cache_resource
# # def load_model():
# #     model_path = "FireSmokeDetection/yolov11_custom4/weights/best.pt"  # Path to your best model
# #     return YOLO(model_path)

# # model = load_model()

# # # File uploader for images
# # uploaded_file = st.file_uploader("Choose an image...", type=["jpg", "jpeg", "png"])

# # if uploaded_file is not None:
# #     # Read and display the uploaded image
# #     image = Image.open(uploaded_file)
# #     st.image(image, caption="Uploaded Image", use_column_width=True)

# #     # Convert PIL image to OpenCV format for YOLO processing
# #     image_cv = cv2.cvtColor(np.array(image), cv2.COLOR_RGB2BGR)

# #     # Perform inference
# #     results = model.predict(image_cv, imgsz=640, conf=0.5)  # Adjust confidence threshold as needed

# #     # Process results
# #     annotated_image = results[0].plot()  # Get the image with bounding boxes

# #     # Convert back to PIL for Streamlit display
# #     annotated_image_pil = Image.fromarray(cv2.cvtColor(annotated_image, cv2.COLOR_BGR2RGB))

# #     # Display the results
# #     st.image(annotated_image_pil, caption="Detection Results", use_column_width=True)

# #     # Display detection details
# #     st.write("### Detection Results")
# #     if results[0].boxes:
# #         for box in results[0].boxes:
# #             class_id = int(box.cls)
# #             class_name = model.names[class_id]
# #             confidence = box.conf.item()
# #             st.write(f"**Class**: {class_name}, **Confidence**: {confidence:.2f}")
# #     else:
# #         st.write("No objects detected in the image.")

# # # Optional: Add a sidebar for additional settings
# # with st.sidebar:
# #     st.header("Settings")
# #     confidence_threshold = st.slider("Confidence Threshold", 0.1, 1.0, 0.5)
# #     st.write("Adjust the confidence threshold for detections.")

# # if __name__ == "__main__":
# #     st.write("Developed with Ultralytics YOLOv11 and Streamlit")





# #perfectttttt codeeeeeeeeee forrrrrrrrrrrrrrrrr iimagessssssssssssss


# import os
# from ultralytics import YOLO
# import cv2

# # Define paths
# model_path = "D:/agun/NEWFireSmokeDataset_YoloModels/FireSmokeDetection/yolov11_custom5_optimized43/weights/best.pt"  # Path to your trained model
# input_folder = "D:/FireSmokeDataset.v2i.yolov11_12000/test/images"  # Path to folder with test images
# output_folder = "FireSmokeDetection/yolov11_custom4/test_results"   # Path for saving results

# # Create output folder if it doesn't exist
# os.makedirs(output_folder, exist_ok=True)

# # Load the trained YOLOv11 model
# model = YOLO(model_path)

# # Get list of images in the input folder
# image_extensions = [".jpg", ".jpeg", ".png"]
# image_files = [f for f in os.listdir(input_folder) if os.path.splitext(f)[1].lower() in image_extensions]

# # Process each image
# for image_file in image_files:
#     # Read image
#     image_path = os.path.join(input_folder, image_file)
#     image = cv2.imread(image_path)
#     if image is None:
#         print(f"Failed to load image: {image_path}")
#         continue

#     # Perform inference
#     results = model.predict(image, imgsz=640, conf=0.5)  # Adjust confidence threshold as needed

#     # Get annotated image with bounding boxes
#     annotated_image = results[0].plot()

#     # Save annotated image to output folder
#     output_path = os.path.join(output_folder, f"result_{image_file}")
#     cv2.imwrite(output_path, annotated_image)
#     print(f"Saved result for {image_file} to {output_path}")

#     # Optional: Print detection details
#     if results[0].boxes:
#         print(f"Detections for {image_file}:")
#         for box in results[0].boxes:
#             class_id = int(box.cls)
#             class_name = model.names[class_id]
#             confidence = box.conf.item()
#             print(f"  Class: {class_name}, Confidence: {confidence:.2f}")
#     else:
#         print(f"No objects detected in {image_file}")

# print(f"Processing complete. Results saved to {output_folder}")

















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
# from datetime import datetime
# import pandas as pd
# import os
# # ============ Streamlit UI Setup ============
# st.set_page_config(page_title="IEMA FireSight", layout="wide")
# logo = Image.open("IEMA Logo trademarked.jpg")

# col1, col2 = st.columns([1, 5])
# with col1:
#     st.image(logo, width=100)
# with col2:
#     st.title("IEMA FireSight")

# st.markdown("> **Description:** AI-powered fire and smoke detection using YOLOv11 and camera feed.")
# st.markdown("> **Disclaimer:** Alerts based on visual detection only. Not a substitute for sensor-based safety systems.")

# # ============ Email Alert Function ============
# def send_alert_email(image_path, receiver_email="indrakshi.iema@gmail.com"):
#     sender = "ak.iema9990@gmail.com"
#     password = "cjpdzamxisoupevo"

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
# model = YOLO("FireSmokeDetection/yolov11m_final2/weights/best.pt")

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
#     temp_placeholder = None

#     detection_log = []  # Log data for sidebar display

#     with st.sidebar:
#         st.markdown("### 📄 Detection Log")
#         log_table = st.empty()

#     while cap.isOpened():
#         ret, frame = cap.read()
#         if not ret:
#             break  # Stop when video ends or webcam interrupted

#         frame_skip += 1
#         if frame_skip % 2 != 0:
#             continue

#         results = model(frame, imgsz=640, conf=0.5)
#         annotated_frame = results[0].plot()
#         boxes = results[0].boxes
#         names = results[0].names
#         classes = boxes.cls.cpu().numpy().astype(int)
#         detected_labels = [names[c] for c in classes]

#         FRAME_WINDOW.image(annotated_frame, channels="BGR", use_container_width=True)
#         first_frame_shown = True
#         time.sleep(0.01)

#         if first_frame_shown:
#             if temp_placeholder is None:
#                 temp_placeholder = st.empty()

#             status_msgs = []
#             detections_this_frame = []

#             if 'fire' in detected_labels:
#                 fire_temp = round(random.uniform(150.0, 500.0), 1)
#                 status_msgs.append(f"🔥 **High temperature region detected: {fire_temp}°C (approx 150–500°C)**")
#                 detections_this_frame.append(("Fire", fire_temp))

#             if 'smoke' in detected_labels:
#                 smoke_temp = round(random.uniform(70.0, 120.0), 1)
#                 status_msgs.append(f"💨 **Rising temperature due to smoke: {smoke_temp}°C (approx 70–120°C)**")
#                 detections_this_frame.append(("Smoke", smoke_temp))

#             if 'fire' not in detected_labels and 'smoke' not in detected_labels:
#                 normal_temp = round(random.uniform(25.0, 35.0), 1)
#                 status_msgs.append(f"✅ **Normal temperature: {normal_temp}°C (approx 25–35°C)**")
#                 detections_this_frame.append(("Normal", normal_temp))

#             if status_msgs:
#                 temp_placeholder.markdown("<br>".join(status_msgs), unsafe_allow_html=True)
#             else:
#                 temp_placeholder.empty()

#             # Add to log
#             timestamp = datetime.now().strftime("%H:%M:%S")
#             for label, temp in detections_this_frame:
#                 detection_log.append({
#                     "Time": timestamp,
#                     "Detection": label,
#                     "Temperature (°C)": temp
#                 })

#             # Show updated log in sidebar
#             df_log = pd.DataFrame(detection_log)
#             log_table.dataframe(df_log, use_container_width=True)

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
#     if source_type == "Video File":
#          os.remove(source)  # Clean up temporary video file
#     st.success("✅ Detection ended. All results logged.")











# import streamlit as st
# import cv2
# import tempfile
# import os
# from ultralytics import YOLO

# # 🔥 Path to your trained model
# MODEL_PATH = "D:/agun/NEWFireSmokeDataset_YoloModels/FireSmokeDetection/yolov11m_final2/weights/best.pt"

# # Load YOLOv11m model
# @st.cache_resource
# def load_model():
#     return YOLO(MODEL_PATH)

# model = load_model()

# st.title("🔥 Fire & Smoke Detection - YOLOv11m")
# st.sidebar.header("Choose Input Source")

# input_source = st.sidebar.radio("Select input type", ("📁 Upload Video", "🎥 Use Webcam"))

# # Predict and annotate frame
# def detect_and_display(frame):
#     results = model.predict(frame, imgsz=640, conf=0.5)
#     annotated_frame = results[0].plot()
#     return annotated_frame

# # -------------------------------
# # 📁 VIDEO UPLOAD MODE
# # -------------------------------
# if input_source == "📁 Upload Video":
#     uploaded_file = st.file_uploader("Upload a video file", type=["mp4", "avi", "mov"])

#     if uploaded_file is not None:
#         # Create a temporary file to store uploaded video
#         tfile = tempfile.NamedTemporaryFile(delete=False)
#         tfile.write(uploaded_file.read())
#         tfile.close()  # ✅ Close it so OpenCV can access it

#         # Open video using OpenCV
#         cap = cv2.VideoCapture(tfile.name)
#         stframe = st.empty()

#         while cap.isOpened():
#             ret, frame = cap.read()
#             if not ret:
#                 break

#             annotated_frame = detect_and_display(frame)
#             stframe.image(annotated_frame, channels="BGR", use_container_width=True)

#         cap.release()
#         del cap  # ✅ Explicitly delete the capture object

#         # Safely remove temporary file
#         try:
#             os.unlink(tfile.name)
#         except Exception as e:
#             st.warning(f"⚠️ Could not delete temp file: {e}")

#         st.success("✅ Video processing complete.")

# # -------------------------------
# # 🎥 WEBCAM MODE
# # -------------------------------
# elif input_source == "🎥 Use Webcam":
#     stframe = st.empty()
#     run_webcam = st.checkbox("Start Webcam")

#     if run_webcam:
#         cap = cv2.VideoCapture(0)

#         while cap.isOpened():
#             ret, frame = cap.read()
#             if not ret:
#                 st.error("⚠️ Failed to read from webcam.")
#                 break

#             annotated_frame = detect_and_display(frame)
#             stframe.image(annotated_frame, channels="BGR", use_container_width=True)

#         cap.release()
#         st.info("📷 Webcam stream ended.")

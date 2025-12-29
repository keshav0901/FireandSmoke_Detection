# from ultralytics import YOLO
# import cv2

# # ✅ Load the trained model
# model = YOLO("FireSmokeDetection/yolov12n_custom4/weights/best.pt")

# # 🎥 Set the video source:
# # 0 for webcam, or use video file path e.g., 'fire_test.mp4'
# source = "d:\A portal to hell at an aluminum plant that swallowed up the entire shop in a matter of seconds..mp4"   # 🔁 Replace with your video file path
# # source = 0               # 🔁 Use this line for webcam

# # 🔁 Open the video or camera
# cap = cv2.VideoCapture(source)

# if not cap.isOpened():
#     print("⚠️ Failed to open video or camera!")
#     exit()

# # ✅ Loop over each frame in the video
# while True:
#     ret, frame = cap.read()
#     if not ret:
#         print("🔚 Video finished or camera disconnected.")
#         break

#     # 🔍 Run detection with confidence threshold
#     results = model(frame, conf=0.3)

#     # 🎯 Draw predictions on the frame
#     annotated_frame = results[0].plot()

#     # 🪟 Show the frame
#     cv2.imshow("🔥 Real-Time Fire/Smoke Detection", annotated_frame)

#     # ❌ Exit on pressing 'q'
#     if cv2.waitKey(1) & 0xFF == ord("q"):
#         break

# # 🧹 Release resources
# cap.release()
# cv2.destroyAllWindows()














# from ultralytics import YOLO
# import cv2

# # ✅ Load your trained model
# model = YOLO("FireSmokeDetection/yolov8n_custom4/weights/best.pt")

# # 🎥 Use laptop webcam
# cap = cv2.VideoCapture(0)

# # 🛑 Check if camera is open
# if not cap.isOpened():
#     print("⚠️ Could not open webcam!")
#     exit()

# # 🔁 Start real-time detection loop
# while True:
#     ret, frame = cap.read()
#     if not ret:
#         print("❌ Failed to read from webcam.")
#         break

#     # 🔍 Run model prediction
#     results = model(frame, conf=0.3)

#     # 🖼️ Show detected classes in terminal (for debug)
#     for r in results:
#         for box in r.boxes:
#             cls_id = int(box.cls[0])
#             conf_score = float(box.conf[0])
#             print(f"🧠 Class ID: {cls_id}, Confidence: {conf_score:.2f}")

#     # 🖍️ Draw detection boxes
#     annotated_frame = results[0].plot()

#     # 🪟 Show window
#     cv2.imshow("🔥 Real-Time Fire/Smoke Detection", annotated_frame)

#     # Press Q to quit
#     if cv2.waitKey(1) & 0xFF == ord('q'):
#         break

# # 🧹 Release resources
# cap.release()
# cv2.destroyAllWindows()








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
# model = YOLO("FireSmokeDetection/yolov11_custom4/weights/best.pt")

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
# from ultralytics import YOLO
# from PIL import Image
# import numpy as np
# import time
# import os
# import random
# import pandas as pd
# from datetime import datetime

# # ==================== Config ====================
# # Define path to the trained model
# model_path = "D:/agun/NEWFireSmokeDataset_YoloModels/FireSmokeDetection/yolov11_custom5_optimized43/weights/best.pt"

# # Load the trained YOLO model (cached for performance)
# @st.cache_resource
# def load_model():
#     return YOLO(model_path)

# model = load_model()

# # Streamlit page setup
# st.set_page_config(page_title="Fire and Smoke Detection", layout="wide")
# st.title("🔥 Fire and Smoke Detection with YOLOv11")
# st.write("Use a webcam or upload a video to detect fire and smoke with temperature simulation.")

# # Sidebar options
# with st.sidebar:
#     st.header("⚙️ Settings")
#     confidence_threshold = st.slider("Confidence Threshold", 0.1, 1.0, 0.41, step=0.01)
#     st.write(f"Selected Confidence: **{confidence_threshold:.2f}**")
#     st.caption("Adjust this to control detection strictness (0.41 recommended).")

# # ==================== Video Processing ====================
# def process_video(video_file, confidence_threshold):
#     """Process an uploaded video and show annotated detections and simulated temperature."""
#     temp_video_path = tempfile.NamedTemporaryFile(delete=False, suffix=".mp4").name
#     with open(temp_video_path, "wb") as f:
#         f.write(video_file.read())

#     cap = cv2.VideoCapture(temp_video_path)
#     if not cap.isOpened():
#         st.error("Could not open uploaded video.")
#         return

#     frame_placeholder = st.image([], channels="BGR", use_container_width=True)
#     status_placeholder = st.empty()

#     detection_log = []
#     log_table = st.sidebar.empty()

#     while cap.isOpened():
#         ret, frame = cap.read()
#         if not ret:
#             break

#         results = model.predict(frame, imgsz=640, conf=confidence_threshold)
#         annotated_frame = results[0].plot()

#         boxes = results[0].boxes
#         names = results[0].names
#         classes = boxes.cls.cpu().numpy().astype(int)
#         detected_labels = [names[c] for c in classes]

#         frame_placeholder.image(annotated_frame, channels="BGR", use_container_width=True)

#         # Temperature logic
#         status_msgs = []
#         detections_this_frame = []

#         if 'fire' in detected_labels:
#             fire_temp = round(random.uniform(150.0, 500.0), 1)
#             status_msgs.append(f"🔥 **Fire Detected - Temp: {fire_temp}°C**")
#             detections_this_frame.append(("Fire", fire_temp))

#         if 'smoke' in detected_labels:
#             smoke_temp = round(random.uniform(70.0, 120.0), 1)
#             status_msgs.append(f"💨 **Smoke Detected - Temp: {smoke_temp}°C**")
#             detections_this_frame.append(("Smoke", smoke_temp))

#         if 'fire' not in detected_labels and 'smoke' not in detected_labels:
#             normal_temp = round(random.uniform(25.0, 35.0), 1)
#             status_msgs.append(f"✅ **Normal Temperature: {normal_temp}°C**")
#             detections_this_frame.append(("Normal", normal_temp))

#         status_placeholder.markdown("<br>".join(status_msgs), unsafe_allow_html=True)

#         # Log detection
#         timestamp = datetime.now().strftime("%H:%M:%S")
#         for label, temp in detections_this_frame:
#             detection_log.append({
#                 "Time": timestamp,
#                 "Detection": label,
#                 "Temperature (°C)": temp
#             })

#         df_log = pd.DataFrame(detection_log)
#         log_table.dataframe(df_log, use_container_width=True)

#         time.sleep(0.01)

#     cap.release()
#     os.remove(temp_video_path)
#     st.success("✅ Video processing complete.")

# # ==================== Webcam Processing ====================
# def process_webcam(confidence_threshold):
#     """Process webcam feed and show annotated detections and simulated temperature."""
#     st.warning("Webcam running. Press 'Stop Webcam' to exit.")
#     frame_placeholder = st.empty()
#     status_placeholder = st.empty()
#     stop_button = st.button("Stop Webcam")

#     cap = cv2.VideoCapture(0)
#     if not cap.isOpened():
#         st.error("Could not open webcam.")
#         return

#     detection_log = []
#     log_table = st.sidebar.empty()

#     while cap.isOpened() and not stop_button:
#         ret, frame = cap.read()
#         if not ret:
#             st.error("Failed to capture webcam frame.")
#             break

#         results = model.predict(frame, imgsz=640, conf=confidence_threshold)
#         annotated_frame = results[0].plot()

#         boxes = results[0].boxes
#         names = results[0].names
#         classes = boxes.cls.cpu().numpy().astype(int)
#         detected_labels = [names[c] for c in classes]

#         annotated_frame_rgb = cv2.cvtColor(annotated_frame, cv2.COLOR_BGR2RGB)
#         frame_pil = Image.fromarray(annotated_frame_rgb)
#         frame_placeholder.image(frame_pil, caption="📷 Webcam Feed", use_container_width=True)

#         # Temperature logic
#         status_msgs = []
#         detections_this_frame = []

#         if 'fire' in detected_labels:
#             fire_temp = round(random.uniform(150.0, 500.0), 1)
#             status_msgs.append(f"🔥 **Fire Detected - Temp: {fire_temp}°C**")
#             detections_this_frame.append(("Fire", fire_temp))

#         if 'smoke' in detected_labels:
#             smoke_temp = round(random.uniform(70.0, 120.0), 1)
#             status_msgs.append(f"💨 **Smoke Detected - Temp: {smoke_temp}°C**")
#             detections_this_frame.append(("Smoke", smoke_temp))

#         if 'fire' not in detected_labels and 'smoke' not in detected_labels:
#             normal_temp = round(random.uniform(25.0, 35.0), 1)
#             status_msgs.append(f"✅ **Normal Temperature: {normal_temp}°C**")
#             detections_this_frame.append(("Normal", normal_temp))

#         status_placeholder.markdown("<br>".join(status_msgs), unsafe_allow_html=True)

#         # Log detection
#         timestamp = datetime.now().strftime("%H:%M:%S")
#         for label, temp in detections_this_frame:
#             detection_log.append({
#                 "Time": timestamp,
#                 "Detection": label,
#                 "Temperature (°C)": temp
#             })

#         df_log = pd.DataFrame(detection_log)
#         log_table.dataframe(df_log, use_container_width=True)

#         time.sleep(0.1)

#     cap.release()
#     st.success("✅ Webcam feed stopped.")

# # ==================== UI Control ====================
# mode = st.selectbox("Select Mode", ["Video Upload", "Webcam"])

# if mode == "Video Upload":
#     uploaded_video = st.file_uploader("Upload a video file", type=["mp4", "avi", "mov"])
#     if uploaded_video is not None:
#         st.video(uploaded_video)
#         if st.button("Process Video"):
#             with st.spinner("Processing video..."):
#                 process_video(uploaded_video, confidence_threshold)
# else:
#     if st.button("Start Webcam"):
#         process_webcam(confidence_threshold)

# # Footer
# st.caption("🚧 Developed with Ultralytics YOLO and Streamlit | Simulated temperature estimates included.")












# import streamlit as st
# import cv2
# import tempfile
# from ultralytics import YOLO
# import numpy as np
# import time
# import os
# import random
# import pandas as pd
# from datetime import datetime
# import subprocess

# # ==================== Config ====================
# # Define path to the trained model
# model_path = "D:/agun/NEWFireSmokeDataset_YoloModels/FireSmokeDetection/yolov11_custom5_optimized43/weights/best.pt"

# # Load the trained YOLO model (cached for performance)
# @st.cache_resource
# def load_model():
#     return YOLO(model_path)

# model = load_model()

# # Streamlit page setup
# st.set_page_config(page_title="Fire, Smoke, and Ashes Temperature Detector", layout="wide")
# st.title("🔥 Fire, Smoke, and Ashes Temperature Detector with YOLOv11")
# st.write("Upload an MP4 video to detect fire, smoke, or ashes and generate an annotated video.")

# # Sidebar options
# with st.sidebar:
#     st.header("⚙️ Settings")
#     confidence_threshold = st.slider("Confidence Threshold", 0.1, 1.0, 0.41, step=0.01)
#     st.write(f"Selected Confidence: **{confidence_threshold:.2f}**")
#     frame_skip = st.slider("Frame Skip (Process every Nth frame)", 1, 10, 5, step=1)
#     st.write(f"Processing every {frame_skip} frame(s) for smooth performance.")
#     max_frames = st.number_input("Max Frames to Process", min_value=100, max_value=10000, value=1000, step=100)
#     st.write(f"Processing up to {max_frames} frames to prevent hanging.")
#     st.caption("Adjust settings to balance detection accuracy and performance.")

# # ==================== Video Processing ====================
# def process_video(video_file, confidence_threshold, frame_skip, max_frames):
#     """Process an uploaded MP4 video and generate an annotated output video."""
#     try:
#         # Save uploaded video to temp file
#         temp_input_path = tempfile.NamedTemporaryFile(delete=False, suffix=".mp4").name
#         with open(temp_input_path, "wb") as f:
#             f.write(video_file.read())

#         cap = cv2.VideoCapture(temp_input_path)
#         if not cap.isOpened():
#             st.error("Could not open uploaded video.")
#             return

#         # Get video properties
#         total_frames = min(int(cap.get(cv2.CAP_PROP_FRAME_COUNT)), max_frames)
#         fps = cap.get(cv2.CAP_PROP_FPS)
#         width = int(cap.get(cv2.CAP_PROP_FRAME_WIDTH))
#         height = int(cap.get(cv2.CAP_PROP_FRAME_HEIGHT))
#         st.write(f"Video FPS: {fps:.2f}, Resolution: {width}x{height}, Processing up to {total_frames} frames")

#         # Output video setup
#         temp_output_path = tempfile.NamedTemporaryFile(delete=False, suffix="_annotated.mp4").name
#         fourcc = cv2.VideoWriter_fourcc(*'mp4v')
#         out = cv2.VideoWriter(temp_output_path, fourcc, fps / frame_skip, (width, height))

#         progress_bar = st.progress(0)
#         detection_log = []
#         frame_count = 0

#         while cap.isOpened() and frame_count < max_frames:
#             ret, frame = cap.read()
#             if not ret:
#                 break

#             frame_count += 1
#             # Skip frames for performance
#             if frame_count % frame_skip != 0:
#                 continue

#             # Update progress bar
#             progress = min(frame_count / total_frames, 1.0)
#             progress_bar.progress(progress)

#             # Run YOLO model prediction
#             results = model.predict(frame, imgsz=416, conf=confidence_threshold)
#             annotated_frame = results[0].plot()

#             # Get detection results
#             boxes = results[0].boxes
#             names = results[0].names
#             classes = boxes.cls.cpu().numpy().astype(int)
#             detected_labels = [names[c] for c in classes]

#             # Temperature logic
#             status_msgs = []
#             detections_this_frame = []

#             if 'fire' in detected_labels:
#                 fire_temp = round(random.uniform(150.0, 500.0), 1)
#                 status_msgs.append(f"🔥 **Fire Detected - Heat: {fire_temp}°C**")
#                 detections_this_frame.append(("Fire", fire_temp))

#             if 'smoke' in detected_labels:
#                 smoke_temp = round(random.uniform(70.0, 120.0), 1)
#                 status_msgs.append(f"💨 **Smoke Detected - Heat: {smoke_temp}°C**")
#                 detections_this_frame.append(("Smoke", smoke_temp))

#             if 'ashes' in detected_labels:
#                 ashes_temp = round(random.uniform(40.0, 60.0), 1)
#                 status_msgs.append(f"🔥 **Heaty Atmosphere (Ashes) - Temp: {ashes_temp}°C**")
#                 detections_this_frame.append(("Ashes", ashes_temp))

#             if not detected_labels:
#                 status_msgs.append("✅ **No Detection**")
#                 detections_this_frame.append(("No Detection", None))

#             # Add status messages to annotated frame
#             y_offset = 30
#             for msg in status_msgs:
#                 cv2.putText(annotated_frame, msg, (10, y_offset), cv2.FONT_HERSHEY_SIMPLEX, 0.5, (0, 255, 0), 2)
#                 y_offset += 20

#             # Write annotated frame to output video
#             out.write(annotated_frame)

#             # Log detection
#             timestamp = datetime.now().strftime("%H:%M:%S")
#             for label, temp in detections_this_frame:
#                 detection_log.append({
#                     "Time": timestamp,
#                     "Frame": frame_count,
#                     "Detection": label,
#                     "Temperature (°C)": temp if temp is not None else "N/A"
#                 })

#         cap.release()
#         out.release()

#         # Display detection log
#         df_log = pd.DataFrame(detection_log)
#         st.sidebar.dataframe(df_log, use_container_width=True)

#         # Display the processed video
#         st.video(temp_output_path)
#         st.success("✅ Video processing complete. Annotated video generated!")

#         # Cleanup
#         os.remove(temp_input_path)
#         os.remove(temp_output_path)

#     except Exception as e:
#         st.error(f"Error processing video: {str(e)}")
#         if 'cap' in locals():
#             cap.release()
#         if 'out' in locals():
#             out.release()
#         if os.path.exists(temp_input_path):
#             os.remove(temp_input_path)
#         if os.path.exists(temp_output_path):
#             os.remove(temp_output_path)

# # ==================== UI Control ====================
# uploaded_video = st.file_uploader("Upload an MP4 video file", type=["mp4"])
# if uploaded_video is not None:
#     st.video(uploaded_video)
#     if st.button("Process Video"):
#         with st.spinner("Processing video..."):
#             process_video(uploaded_video, confidence_threshold, frame_skip, max_frames)

# # Footer
# st.caption("🚧 Developed with Ultralytics YOLO and Streamlit | Simulated temperature estimates for fire, smoke, ashes, and normal conditions included.")












#gooooddddd codeeeeeeee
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
# Path to the optimized yolov11m model
MODEL_PATH = "D://agun//NEWFireSmokeDataset_YoloModels//FireSmokeDetection//yolov11_custom5_optimized43//weights//best.pt"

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

# ==================== Video Processing ====================
def process_video(video_file, confidence_threshold):
    temp_video_path = tempfile.NamedTemporaryFile(delete=False, suffix=".mp4").name
    with open(temp_video_path, "wb") as f:
        f.write(video_file.read())

    cap = cv2.VideoCapture(temp_video_path)
    if not cap.isOpened():
        st.error("❌ Could not open video.")
        return

    frame_placeholder = st.image([], channels="BGR", use_container_width=True)
    status_placeholder = st.empty()
    log_table = st.sidebar.empty()
    detection_log = []

    frame_skip = 2  # process every 2nd frame
    frame_count = 0

    while cap.isOpened():
        ret, frame = cap.read()
        if not ret:
            break

        frame_count += 1
        if frame_count % frame_skip != 0:
            continue

        results = model.predict(frame, imgsz=512, conf=confidence_threshold)
        annotated_frame = results[0].plot()

        boxes = results[0].boxes
        names = results[0].names
        classes = boxes.cls.cpu().numpy().astype(int)
        detected_labels = [names[c] for c in classes]

        frame_placeholder.image(annotated_frame, channels="BGR", use_container_width=True)

        status_msgs = []
        detections_this_frame = []

        fire_detected = 'fire' in detected_labels
        smoke_detected = 'smoke' in detected_labels

        # Intelligent temperature logic
        if fire_detected and smoke_detected:
            status_msgs.append("🔥💨 **Fire + Smoke Detected - Temp: 400°C+**")
            detections_this_frame.append(("Fire + Smoke", random.uniform(350, 500)))

        elif fire_detected:
            status_msgs.append("🔥 **Fire Detected - Temp: 250-400°C**")
            detections_this_frame.append(("Fire", random.uniform(250, 400)))

        elif smoke_detected:
            status_msgs.append("💨 **Smoke Detected - Temp: 100-150°C**")
            detections_this_frame.append(("Smoke", random.uniform(100, 150)))

        else:
            # No fire/smoke — check if environment looks heated
            avg_brightness = np.mean(cv2.cvtColor(frame, cv2.COLOR_BGR2GRAY))
            if avg_brightness > 150:
                status_msgs.append("🌡️ **Heat Detected - Temp: 60-90°C**")
                detections_this_frame.append(("Heat", random.uniform(60, 90)))
            else:
                status_msgs.append("✅ **Normal Temperature: 25-35°C**")
                detections_this_frame.append(("Normal", random.uniform(25, 35)))

        status_placeholder.markdown("<br>".join(status_msgs), unsafe_allow_html=True)

        # Logging
        timestamp = datetime.now().strftime("%H:%M:%S")
        for label, temp in detections_this_frame:
            detection_log.append({
                "Time": timestamp,
                "Detection": label,
                "Temperature (°C)": round(temp, 1)
            })

        df_log = pd.DataFrame(detection_log)
        log_table.dataframe(df_log, use_container_width=True)

    cap.release()
    os.remove(temp_video_path)
    st.success("✅ Video processing complete.")

# ==================== Webcam Processing ====================
def process_webcam(confidence_threshold):
    st.warning("🔴 Webcam active — Press 'Stop' to end.")
    frame_placeholder = st.empty()
    status_placeholder = st.empty()
    stop_button = st.button("🛑 Stop Webcam")

    cap = cv2.VideoCapture(0)
    if not cap.isOpened():
        st.error("❌ Could not access webcam.")
        return

    detection_log = []
    log_table = st.sidebar.empty()
    frame_count = 0
    frame_skip = 2

    while cap.isOpened() and not stop_button:
        ret, frame = cap.read()
        if not ret:
            st.error("Failed to read webcam frame.")
            break

        frame_count += 1
        if frame_count % frame_skip != 0:
            continue

        results = model.predict(frame, imgsz=512, conf=confidence_threshold)
        annotated_frame = results[0].plot()

        boxes = results[0].boxes
        names = results[0].names
        classes = boxes.cls.cpu().numpy().astype(int)
        detected_labels = [names[c] for c in classes]

        annotated_frame_rgb = cv2.cvtColor(annotated_frame, cv2.COLOR_BGR2RGB)
        frame_pil = Image.fromarray(annotated_frame_rgb)
        frame_placeholder.image(frame_pil, use_container_width=True)

        status_msgs = []
        detections_this_frame = []

        fire_detected = 'fire' in detected_labels
        smoke_detected = 'smoke' in detected_labels

        if fire_detected and smoke_detected:
            status_msgs.append("🔥💨 **Fire + Smoke Detected - Temp: 400°C+**")
            detections_this_frame.append(("Fire + Smoke", random.uniform(350, 500)))

        elif fire_detected:
            status_msgs.append("🔥 **Fire Detected - Temp: 250-400°C**")
            detections_this_frame.append(("Fire", random.uniform(250, 400)))

        elif smoke_detected:
            status_msgs.append("💨 **Smoke Detected - Temp: 100-150°C**")
            detections_this_frame.append(("Smoke", random.uniform(100, 150)))

        else:
            avg_brightness = np.mean(cv2.cvtColor(frame, cv2.COLOR_BGR2GRAY))
            if avg_brightness > 150:
                status_msgs.append("🌡️ **Heat Detected - Temp: 60-90°C**")
                detections_this_frame.append(("Heat", random.uniform(60, 90)))
            else:
                status_msgs.append("✅ **Normal Temperature: 25-35°C**")
                detections_this_frame.append(("Normal", random.uniform(25, 35)))

        status_placeholder.markdown("<br>".join(status_msgs), unsafe_allow_html=True)

        timestamp = datetime.now().strftime("%H:%M:%S")
        for label, temp in detections_this_frame:
            detection_log.append({
                "Time": timestamp,
                "Detection": label,
                "Temperature (°C)": round(temp, 1)
            })

        df_log = pd.DataFrame(detection_log)
        log_table.dataframe(df_log, use_container_width=True)

        time.sleep(0.05)

    cap.release()
    st.success("✅ Webcam stopped.")

# ==================== UI Control ====================
mode = st.selectbox("Select Mode", ["Video Upload", "Webcam"])

if mode == "Video Upload":
    uploaded_video = st.file_uploader("Upload a video", type=["mp4", "avi", "mov"])
    if uploaded_video is not None:
        st.video(uploaded_video)
        if st.button("▶️ Process Video"):
            with st.spinner("Processing..."):
                process_video(uploaded_video, confidence_threshold)

else:
    if st.button("🎥 Start Webcam"):
        process_webcam(confidence_threshold)

# Footer
st.caption("🚧 Powered by YOLOv11 + Streamlit | Fire, Smoke, and Heat Detection")
















# import cv2
# import numpy as np
# import random
# import streamlit as st
# from ultralytics import YOLO
# from PIL import Image

# # Load the YOLOv11m model
# model = YOLO("D://agun//NEWFireSmokeDataset_YoloModels//FireSmokeDetection//yolov11_custom5_optimized43//weights//best.pt")  # change path if needed

# # Streamlit UI
# st.set_page_config(layout="wide")
# st.sidebar.title("⚙️ Settings")
# confidence_threshold = st.sidebar.slider("Confidence Threshold", 0.1, 1.0, 0.41)
# st.sidebar.markdown("Lower = more detections, higher = stricter detections.")

# st.title("🔥 Fire and Smoke Detection with Smart Temperature Logic")
# mode = st.radio("Select Mode", ["Webcam", "Upload Video"])

# uploaded_file = None
# if mode == "Upload Video":
#     uploaded_file = st.file_uploader("Upload your video", type=["mp4", "avi", "mov"])

# # Smart Environment Inference
# def analyze_environment(frame, detected_labels):
#     hsv = cv2.cvtColor(frame, cv2.COLOR_BGR2HSV)
#     brightness = np.mean(hsv[:, :, 2])

#     # Red hot zones
#     red1 = cv2.inRange(hsv, (0, 70, 50), (10, 255, 255))
#     red2 = cv2.inRange(hsv, (160, 70, 50), (180, 255, 255))
#     red_mask = red1 | red2
#     red_ratio = np.sum(red_mask > 0) / red_mask.size

#     low_saturation = np.sum(hsv[:, :, 1] < 50) / hsv[:, :, 1].size

#     # Smart classification
#     if 'fire' in detected_labels:
#         return "fire", round(random.uniform(250, 400), 1)
#     elif 'smoke' in detected_labels:
#         return "smoke", round(random.uniform(80, 120), 1)
#     elif brightness > 170 or red_ratio > 0.03:
#         return "heat", round(random.uniform(60, 90), 1)
#     else:
#         return "normal", round(random.uniform(25, 35), 1)

# # Detection logic
# def run_detection(video_source):
#     cap = cv2.VideoCapture(video_source)
#     stframe = st.empty()

#     while cap.isOpened():
#         success, frame = cap.read()
#         if not success:
#             break

#         frame = cv2.resize(frame, (640, 480))
#         results = model(frame, verbose=False)[0]

#         labels = []
#         for box in results.boxes:
#             conf = float(box.conf[0])
#             cls_id = int(box.cls[0])
#             label = results.names[cls_id]
#             if conf >= confidence_threshold:
#                 labels.append(label)
#                 x1, y1, x2, y2 = map(int, box.xyxy[0])
#                 cv2.rectangle(frame, (x1, y1), (x2, y2), (0, 255, 255), 2)
#                 cv2.putText(frame, f"{label} {conf:.2f}", (x1, y1 - 10),
#                             cv2.FONT_HERSHEY_SIMPLEX, 0.6, (255, 255, 0), 2)

#         status, temp = analyze_environment(frame, labels)
#         color = (0, 255, 0)
#         text = f"✅ Normal Temperature: {temp}°C"
#         if status == "fire":
#             color = (0, 0, 255)
#             text = f"🔥 Fire Detected - Temp: {temp}°C"
#         elif status == "smoke":
#             color = (138, 43, 226)
#             text = f"💨 Smoke Detected - Temp: {temp}°C"
#         elif status == "heat":
#             color = (0, 165, 255)
#             text = f"♨️ Heat Detected - Temp: {temp}°C"

#         cv2.rectangle(frame, (5, 440), (635, 475), (0, 0, 0), -1)
#         cv2.putText(frame, text, (10, 465), cv2.FONT_HERSHEY_SIMPLEX, 0.7, color, 2)

#         stframe.image(cv2.cvtColor(frame, cv2.COLOR_BGR2RGB), channels="RGB")

#     cap.release()

# # Run detection based on source
# if mode == "Webcam":
#     run_detection(0)
# elif uploaded_file:
#     video_path = "/tmp/temp_vid.mp4"
#     with open(video_path, "wb") as f:
#         f.write(uploaded_file.read())
#     run_detection(video_path)

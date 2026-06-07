import streamlit as st
import cv2

from ultralytics import YOLO
from deep_sort_realtime.deepsort_tracker import DeepSort

st.set_page_config(page_title="Object Detection & Tracking")

st.title("Object Detection & Tracking")

# Load YOLO model
model = YOLO("yolov8n.pt")

# Initialize Deep SORT
tracker = DeepSort(max_age=30)

run = st.checkbox("Start Camera")

frame_window = st.image([])

if run:

    cap = cv2.VideoCapture(0)

    while run:

        success, frame = cap.read()

        if not success:
            st.error("Cannot access webcam")
            break

        # YOLO Detection
        results = model(frame)[0]

        detections = []

        for box in results.boxes:

            x1, y1, x2, y2 = box.xyxy[0].tolist()

            confidence = float(box.conf[0])

            class_id = int(box.cls[0])

            label = model.names[class_id]

            detections.append(
                (
                    [x1, y1, x2 - x1, y2 - y1],
                    confidence,
                    label
                )
            )

        # Deep SORT Tracking
        tracks = tracker.update_tracks(
            detections,
            frame=frame
        )

        for track in tracks:

            if not track.is_confirmed():
                continue

            track_id = track.track_id

            l, t, r, b = track.to_ltrb()

            cv2.rectangle(
                frame,
                (int(l), int(t)),
                (int(r), int(b)),
                (0, 255, 0),
                2
            )

            cv2.putText(
                frame,
                f"ID {track_id}",
                (int(l), int(t) - 10),
                cv2.FONT_HERSHEY_SIMPLEX,
                0.7,
                (0, 255, 0),
                2
            )

        frame_window.image(
            frame,
            channels="BGR"
        )

    cap.release()
# Object Detection and Tracking (CodeAlpha Task 4)

## Project Overview
This project is a real-time Object Detection and Tracking system developed as part of my CodeAlpha internship.

It uses a webcam feed to detect objects using YOLOv8 and tracks them using Deep SORT. Each detected object is assigned a unique tracking ID and displayed with bounding boxes in real time.

---

## Architecture
Webcam / Video Input  
&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;↓  
YOLOv8 (Object Detection)  
&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;↓  
Deep SORT (Object Tracking)  
&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;↓  
Bounding Boxes + Tracking IDs  

---

## Features
- Real-time webcam-based object detection
- YOLOv8 pre-trained model
- Deep SORT tracking algorithm
- Unique tracking ID for each object
- Bounding boxes with labels

---

## Technologies Used
- Python
- Streamlit
- OpenCV
- YOLOv8 (Ultralytics)
- Deep SORT
- NumPy

---

## Installation

Install required dependencies:

```bash
pip install -r requirements.txt

## How to Run
Run the application using:
Bash
streamlit run app.py

📌 Note
The file yolov8n.pt is a pre-trained YOLOv8 model file.
It is a binary file and cannot be opened directly. It is used internally by the YOLO model for object detection.
You may see an “unsupported file format” message when opening it — this is normal and does not indicate any error.
## Author
Zuhara Jaleela
CodeAlpha Intern
LinkedIn: https://www.linkedin.com/in/zuhara-jaleela-7b791a2b1?utm_source=share_via&utm_content=profile&utm_medium=member_android
# YOLOv8 Real-Time Object Detection System

## Overview

This project implements a real-time object detection system using the YOLOv8 deep learning model and OpenCV. The system captures video from a webcam (or video file), performs object detection in real time, and displays bounding boxes with labels and confidence scores.

The project was developed as part of a computer vision portfolio to demonstrate practical implementation of modern object detection pipelines using Python.

---

## Features

* Real-time object detection via webcam
* Pretrained YOLOv8 model integration
* Bounding box visualization with labels
* Lightweight and fast inference
* Easy customization for custom datasets
* Ready for further deployment or research extension

---

## Tech Stack

* Python 3.x
* Ultralytics YOLOv8
* OpenCV
* NumPy

---

## Project Structure

```
object-detection-yolo/
│
├── detect.py           # Main detection script
├── requirements.txt    # Dependencies
├── README.md
└── .gitignore
```

---

## Installation

### 1. Clone the repository

```
git clone https://github.com/nyuannata/object-detection-yolo.git
cd object-detection-yolo
```

---

### 2. Create virtual environment (recommended)

```
python -m venv venv
```

Activate environment:

**Windows**

```
venv\Scripts\activate
```

**Mac/Linux**

```
source venv/bin/activate
```

---

### 3. Install dependencies

```
pip install -r requirements.txt
```

---

## How to Run

### Real-time detection using webcam

```
python detect.py
```

Press:

* `Q` to quit the application.

The YOLO model will automatically download the pretrained weights on first run.

---

## Example Use Cases

* CCTV object monitoring
* Smart parking detection
* Retail analytics
* Safety equipment detection
* AI surveillance prototype

---

## Model Information

This project uses:

**YOLOv8 Nano (yolov8n.pt)**

Advantages:

* Lightweight model
* Fast inference on CPU
* Suitable for entry-level hardware
* Good baseline accuracy

You can switch models easily:

```
yolov8s.pt  -> small
yolov8m.pt  -> medium
yolov8l.pt  -> large
```

---

## Custom Dataset Training (Future Extension)

You can extend this project by training YOLOv8 on a custom dataset:

1. Collect dataset images
2. Annotate using tools like Roboflow or LabelImg
3. Train model with Ultralytics YOLO CLI
4. Replace pretrained weights in `detect.py`

---

## Limitations

* Accuracy depends on pretrained model dataset
* Performance affected by lighting and camera quality
* No tracking or object persistence implemented
* CPU inference slower than GPU

---

## Future Improvements

* Custom object detection training
* Object tracking integration (SORT/DeepSORT)
* GUI dashboard interface
* Web deployment using Streamlit or Flask
* Edge device optimization

---

## Portfolio Purpose

This project demonstrates:

* Real-time computer vision pipeline development
* Deep learning object detection integration
* Python-based AI application deployment
* Practical understanding of YOLO framework

---

## Author

Yuan Nata Nugraha

GitHub: [https://github.com/nyuannata](https://github.com/nyuannata)

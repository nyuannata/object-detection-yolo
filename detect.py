from ultralytics import YOLO
import cv2

# Load model YOLOv8 pretrained
model = YOLO("yolov8n.pt")  # otomatis download pertama kali

# Webcam capture
cap = cv2.VideoCapture(0)

print("Tekan Q untuk keluar")

while True:
    ret, frame = cap.read()
    if not ret:
        break

    # Object detection
    results = model(frame)

    # Render hasil detection
    annotated_frame = results[0].plot()

    cv2.imshow("YOLO Object Detection", annotated_frame)

    if cv2.waitKey(1) & 0xFF == ord("q"):
        break

cap.release()
cv2.destroyAllWindows()

from ultralytics import YOLO
import os

MODEL_PATH = "models/yolo/best.pt"

# fallback if no trained model
if os.path.exists(MODEL_PATH):
    model = YOLO(MODEL_PATH)
else:
    model = YOLO("yolov8n.pt")

def detect_objects(image_path):
    results = model.predict(source=image_path)

    boxes = []

    for r in results:
        for box in r.boxes:
            boxes.append(box.xyxy.tolist())

    return boxes
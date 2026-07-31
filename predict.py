from ultralytics import YOLO
import cv2

MODEL_PATH = "model/best.pt"

model = YOLO(MODEL_PATH)


def predict_image(image_path):

    results = model.predict(
        source=image_path,
        conf=0.4,
        save=False
    )

    detections = []

    result = results[0]

    for box in result.boxes:

        cls = int(box.cls[0])
        label = model.names[cls]

        confidence = float(box.conf[0])

        x1, y1, x2, y2 = map(int, box.xyxy[0])

        detections.append({
            "label": label,
            "confidence": round(confidence * 100, 2),
            "bbox": [x1, y1, x2, y2]
        })

    return detections

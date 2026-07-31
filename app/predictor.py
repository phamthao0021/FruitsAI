from pathlib import Path
import time
import base64
import cv2

from ultralytics import YOLO

# ======================================================
# PATH
# ======================================================

BASE_DIR = Path(__file__).resolve().parent.parent

MODEL_PATH = BASE_DIR / "model" / "best.pt"

print("=" * 60)
print("MODEL :", MODEL_PATH)
print("=" * 60)

if not MODEL_PATH.exists():
    raise FileNotFoundError(f"Model not found: {MODEL_PATH}")

# ======================================================
# LOAD MODEL
# ======================================================

model = YOLO(str(MODEL_PATH))

print("YOLO Model Loaded")

# ======================================================
# PREDICT
# ======================================================

def predict_image(image_path: str):

    image_path = Path(image_path)

    if not image_path.exists():
        raise FileNotFoundError(f"Image not found: {image_path}")

    start = time.time()

    results = model.predict(
        source=str(image_path),
        conf=0.50,
        iou=0.45,
        verbose=False
    )

    result = results[0]

    detections = []

    # ==================================================
    # DETECTIONS
    # ==================================================

    if result.boxes is not None:

        for box in result.boxes:

            cls = int(box.cls[0])

            detections.append({

                "label": model.names[cls],

                "confidence": round(
                    float(box.conf[0]) * 100,
                    2
                ),

                "bbox": list(
                    map(int, box.xyxy[0])
                )

            })

    # ==================================================
    # SORT CONFIDENCE
    # ==================================================

    detections.sort(
        key=lambda x: x["confidence"],
        reverse=True
    )

    # ==================================================
    # DRAW RESULT
    # ==================================================

    annotated = result.plot(
        line_width=2,
        font_size=0.6
    )

    success, buffer = cv2.imencode(
        ".jpg",
        annotated
    )

    image_base64 = ""

    if success:

        image_base64 = (
            "data:image/jpeg;base64,"
            + base64.b64encode(buffer).decode("utf-8")
        )

    end = time.time()

    # ==================================================
    # RETURN
    # ==================================================

    return {

        "success": True,

        "count": len(detections),

        "detections": detections,

        "time_ms": round(
            (end - start) * 1000,
            2
        ),

        "image": image_base64

    }
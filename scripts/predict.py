from ultralytics import YOLO
import cv2

model = YOLO("model/best.pt")


def predict_image(image_path):

    image = cv2.imread(image_path)

    results = model.predict(image_path, conf=0.4)

    detections = []

    for result in results:

        for box in result.boxes:

            cls = int(box.cls[0])

            label = model.names[cls]

            conf = float(box.conf[0])

            x1, y1, x2, y2 = map(int, box.xyxy[0])

            detections.append({
                "label": label,
                "confidence": round(conf * 100,2),
                "bbox":[x1,y1,x2,y2]
            })

            cv2.rectangle(
                image,
                (x1,y1),
                (x2,y2),
                (0,255,0),
                2
            )

            cv2.putText(
                image,
                f"{label} {conf*100:.1f}%",
                (x1,y1-10),
                cv2.FONT_HERSHEY_SIMPLEX,
                0.6,
                (0,255,0),
                2
            )

    output="uploads/result.jpg"

    cv2.imwrite(output,image)

    return output,detections

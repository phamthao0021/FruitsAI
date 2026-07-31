from ultralytics import YOLO

model = YOLO("yolo11n.pt")

model.train(
    data="dataset/data.yaml",
    epochs=100,
    imgsz=640,
    batch=8,
    workers=2,
    device="0",
    project="runs",
    name="apple_detector",
    pretrained=True,
    cache=True
)
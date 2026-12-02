from ultralytics import YOLO

# Load lightweight YOLOv8 nano model (auto-downloads once)
model = YOLO("yolov8n.pt")

# Run BoT-SORT tracking using your laptop webcam (source=0)
# Press 'q' on the video window to stop
results = model.track(
    source=0,
    tracker="botsort.yaml",
    show=True,
    conf=0.4
)
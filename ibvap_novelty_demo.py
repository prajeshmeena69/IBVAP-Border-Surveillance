import cv2
import numpy as np
from ultralytics import YOLO

model = YOLO("yolov8n.pt")
cap = cv2.VideoCapture(0)

# CLAHE for night-time / low-light border visibility enhancement
clahe = cv2.createCLAHE(clipLimit=2.0, tileGridSize=(8, 8))

while cap.isOpened():
    ret, frame = cap.read()
    if not ret:
        break

    h, w, _ = frame.shape
    # Define a virtual restricted border zone (right half of the frame)
    zone_pts = np.array([[int(w * 0.55), 0], [w, 0], [w, h], [int(w * 0.55), h]], np.int32)

    # Low-light enhancement on luminance channel
    lab = cv2.cvtColor(frame, cv2.COLOR_BGR2LAB)
    l, a, b = cv2.split(lab)
    l = clahe.apply(l)
    enhanced_frame = cv2.cvtColor(cv2.merge((l, a, b)), cv2.COLOR_LAB2BGR)

    # Run BoT-SORT tracking with persist=True for continuous cross-frame tracking
    results = model.track(enhanced_frame, tracker="botsort.yaml", persist=True, conf=0.55, verbose=False)

    intrusion_detected = False
    annotated = enhanced_frame.copy()

    if results[0].boxes.id is not None:
        boxes = results[0].boxes.xyxy.cpu().numpy()
        ids = results[0].boxes.id.int().cpu().tolist()
        clss = results[0].boxes.cls.int().cpu().tolist()

        for box, track_id, cls_id in zip(boxes, ids, clss):
            x1, y1, x2, y2 = map(int, box)

            # Trigger alert as soon as the right edge of the bounding box breaches the border fence
            inside = x2 > int(w * 0.55)
            color = (0, 0, 255) if inside else (0, 255, 0)
            if inside:
                intrusion_detected = True

            label = f"ID:{track_id} {model.names[cls_id]} {'[INTRUDER]' if inside else ''}"
            cv2.rectangle(annotated, (x1, y1), (x2, y2), color, 2)
            cv2.putText(annotated, label, (x1, y1 - 8), cv2.FONT_HERSHEY_SIMPLEX, 0.6, color, 2)

    # Draw virtual border fence
    fence_color = (0, 0, 255) if intrusion_detected else (0, 255, 255)
    cv2.polylines(annotated, [zone_pts], True, fence_color, 2)
    cv2.putText(annotated, "RESTRICTED BORDER ZONE", (int(w * 0.57), 30),
                cv2.FONT_HERSHEY_SIMPLEX, 0.65, fence_color, 2)

    if intrusion_detected:
        cv2.putText(annotated, "ALERT: PERIMETER BREACH!", (20, 40),
                    cv2.FONT_HERSHEY_SIMPLEX, 0.9, (0, 0, 255), 3)

    cv2.imshow("IBVAP - Novelty Prototype (BoT-SORT + Virtual Fence + CLAHE)", annotated)
    if cv2.waitKey(1) & 0xFF == ord("q"):
        break

cap.release()
cv2.destroyAllWindows()
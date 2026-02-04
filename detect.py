from ultralytics import YOLO
import cv2

model = YOLO("yolov8n.pt")

cap = cv2.VideoCapture("video.mp4")
counted_ids = set()
LINE_Y = 300
previous_centers = []
entry_count = 0

while cap.isOpened():
    ret, frame = cap.read()
    if not ret:
        break

    results = model.track(frame, conf=0.4, classes=[0], persist = True)

   # boxes = results[0].boxes
    #current_centers = []

    if results[0].boxes is not None and results[0].boxes.id is not None:
        boxes = results[0].boxes.xyxy.cpu().numpy()
        ids = results[0].boxes.id.cpu().numpy() 
        
        for box,track_id in zip(boxes, ids):
            x1, y1, x2, y2 = map(int, box)
            cv2.rectangle(frame, (x1, y1), (x2, y2), (0, 255, 0), 2)

            cx = int((x1 + x2) / 2)
            cy = int((y1 + y2) / 2)
           # current_centers.append((cx, cy))

            cv2.circle(frame, (cx, cy), 4, (0, 0, 255), -1)

            # Line crossing logic
            #for px, py in previous_centers:
            if cy >= LINE_Y and track_id not in counted_ids:
                counted_ids.add(track_id)
                entry_count += 1


    # Draw id

    cv2.putText(
        frame,
        f"ID: {int(track_id)}",
        (x1, y1 - 5),
        cv2.FONT_HERSHEY_SIMPLEX,
        0.6,
        (255, 255, 0),
        2
    )

    cv2.line(frame, (0, LINE_Y), (frame.shape[1], LINE_Y), (255, 0, 0), 2)

    cv2.putText(
        frame,
        f"Entries: {entry_count}",
        (20, 40),
        cv2.FONT_HERSHEY_SIMPLEX,
        1,
        (0, 255, 0),
        2
    )

    cv2.imshow("People Count (Tracked)", frame)

    if cv2.waitKey(1) & 0xFF == ord("q"):
        break

cap.release()
cv2.destroyAllWindows()

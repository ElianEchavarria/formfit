import time
from pathlib import Path

import cv2
import mediapipe as mp

BaseOptions = mp.tasks.BaseOptions
PoseLandmarker = mp.tasks.vision.PoseLandmarker
PoseLandmarkerOptions = mp.tasks.vision.PoseLandmarkerOptions
VisionRunningMode = mp.tasks.vision.RunningMode

# Build the model path from this script's own folder, not the folder you run it from
MODEL_PATH = Path(__file__).parent / "models" / "pose_landmarker_full.task"

options = PoseLandmarkerOptions(
    base_options=BaseOptions(model_asset_path=str(MODEL_PATH)),
    running_mode=VisionRunningMode.VIDEO,
    num_poses=1,
)

# Initialize default camera
cap = cv2.VideoCapture(0)
if not cap.isOpened():
    print("Error: Could not open camera.")
    raise SystemExit(1)

try:
    with PoseLandmarker.create_from_options(options) as pose_landmarker:
        start_time = time.monotonic()

        while True:
            ret, frame = cap.read()
            if not ret:
                print("Error: Can't receive frame. Exiting...")
                break

            # Detect the pose in this frame
            rgb_frame = cv2.cvtColor(frame, cv2.COLOR_BGR2RGB)
            mp_image = mp.Image(image_format=mp.ImageFormat.SRGB, data=rgb_frame)
            timestamp_ms = int((time.monotonic() - start_time) * 1000)
            result = pose_landmarker.detect_for_video(mp_image, timestamp_ms)

            # Draw a dot on each body landmark
            h, w = frame.shape[:2]
            for pose in result.pose_landmarks:
                for point in pose:
                    center = (int(point.x * w), int(point.y * h))
                    cv2.circle(frame, center, 5, (0, 255, 0), -1)

            # Mirror and display
            cv2.imshow("Camera Feed", cv2.flip(frame, 1))

            if cv2.waitKey(1) & 0xFF == ord("q"):
                break
finally:
    cap.release()
    cv2.destroyAllWindows()
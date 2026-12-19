# FormFit

A real-time exercise coach. It counts **squats, bicep curls and push-ups** from a webcam or a video file, gives live form feedback, and logs every rep to CSV.

Built on the MediaPipe Tasks `PoseLandmarker`, OpenCV and NumPy.

## Setup

MediaPipe needs Python 3.9 to 3.12, so create the venv with 3.12:

```bash
python3.12 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
```

## Run

```bash
python formfit.py --exercise squat              # webcam
python formfit.py --exercise curl --source clip.mp4 --save out.mp4
pytest -q                                        # logic tests, no camera needed
```

Keys: `1` squat, `2` curl, `3` push-up, `r` reset, `q` quit.
On the first run the pose model downloads to `models/`. On macOS, allow camera access for your terminal.

**Camera placement:** film from the side, with your whole body in frame. Angles are measured in 2D, so a side view gives the truest knee and elbow angles.

## How it works

| Stage | What it does | Where |
|---|---|---|
| Pose | 33 body landmarks per frame (VIDEO mode, which tracks between frames) | `create_landmarker` |
| Geometry | Joint angle from the dot product of two vectors; lean measured from vertical | `joint_angle`, `angle_from_vertical` |
| Smoothing | Exponential moving average to remove landmark jitter | `EMA` |
| Counting | A 3-state machine with hysteresis (TOP → DESCENDING → BOTTOM) that rejects half reps | `RepCounter` |
| Form | Per-exercise rules: torso lean, elbow drift, hip sag | `check_form` |
| Output | OpenCV overlay and a `reps.csv` row per rep | `draw_ui`, `RepLogger` |

CSV columns: `timestamp, exercise, rep, valid, duration_s, min_angle, max_angle, issues`.

## Learning roadmap

Work through these in order. Each one teaches a CV or Python idea. Write a test first where you can.

1. **Read the pipeline.** Run `pytest -q`, then change a threshold in `EXERCISES` and watch which tests break.
2. **Tune smoothing.** Try `--alpha 0.1` and `--alpha 0.9` on the same video. Plot raw vs. smoothed angle with matplotlib. *(signal processing)*
3. **One Euro filter.** Replace the EMA with a [One Euro filter](https://gery.casiez.net/1euro/), which smooths heavily when you are still and lightly when you move fast. *(classes, filtering)*
4. **Tempo feedback.** Use `duration_s` to warn "Too fast" on reps under 1 second. *(dataclasses)*
5. **Accuracy benchmark.** Record 5 videos, hand-count the reps, and write `evaluate.py` that reports counting accuracy. This gives you a number for your resume. *(measurement)*
6. **Session summary.** Read `reps.csv` with `pandas` and print reps per exercise, average depth and the most common form issue. *(data analysis)*
7. **Use 3D.** MediaPipe also gives `pose_world_landmarks` in metres. Compute angles in 3D so the camera angle matters less. *(3D geometry)*
8. **Refactor into a package.** Split into `formfit/geometry.py`, `counter.py`, `ui.py` and so on, with type checking (`mypy`). *(project structure)*
9. **Web UI.** Stream results to a browser front end (FastAPI + WebSocket) for a polished UI. *(APIs)*
# formfit

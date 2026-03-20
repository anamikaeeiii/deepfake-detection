import cv2

def analyze(filepath):
    # Open the video file
    cap = cv2.VideoCapture(filepath)

    # If video cannot open
    if not cap.isOpened():
        return {
            "Frame Rate (FPS)": 0,
            "Total Frames": 0,
            "Resolution": "0 x 0",
            "Duration (seconds)": 0
        }

    # Extract properties
    fps = cap.get(cv2.CAP_PROP_FPS)
    frame_count = int(cap.get(cv2.CAP_PROP_FRAME_COUNT))
    width = int(cap.get(cv2.CAP_PROP_FRAME_WIDTH))
    height = int(cap.get(cv2.CAP_PROP_FRAME_HEIGHT))

    # Calculate duration
    if fps > 0:
        duration = frame_count / fps
    else:
        duration = 0

    # Release video
    cap.release()

    # Return results (IMPORTANT: Keys must match app.py)
    return {
        "Frame Rate (FPS)": round(fps, 2),
        "Total Frames": frame_count,
        "Resolution": f"{width} x {height}",
        "Duration (seconds)": round(duration, 2)
    }
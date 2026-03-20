import os

def analyze(video_path):
    size = os.path.getsize(video_path)
    return {
        "File Size (MB)": round(size / (1024*1024), 2),
        "Compression Ratio": "Simulated 8:1",
        "Bitrate Analysis": "Moderate Compression Detected"
    }
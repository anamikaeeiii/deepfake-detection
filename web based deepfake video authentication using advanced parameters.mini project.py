from flask import Flask, render_template, request
import os
import re

import compression
import video_image
import ground_truth
import benchmark
import physiological
import audio_face
import soft_biometric
import human_perception
import anatomical3d
import micro_expression

app = Flask(__name__)
app.config['UPLOAD_FOLDER'] = 'uploads'

if not os.path.exists('uploads'):
    os.makedirs('uploads')

@app.route('/')
def home():
    return render_template('index.html')

@app.route('/upload', methods=['POST'])
def upload():
    file = request.files['video']
    filepath = os.path.join(app.config['UPLOAD_FOLDER'], file.filename)
    file.save(filepath)

    results = {
        "Compression Parameters": compression.analyze(filepath),
        "Video & Image Parameters": video_image.analyze(filepath),
        "Ground Truth Parameters": ground_truth.analyze(filepath),
        "Benchmark Parameters": benchmark.analyze(filepath),
        "Physiological-Behavioral Fusion Features": physiological.analyze(filepath),
        "Audio–Face Cross-Modal Features": audio_face.analyze(filepath),
        "Soft Biometric Stability Features": soft_biometric.analyze(filepath),
        "Human Perception Inspired Features": human_perception.analyze(filepath),
        "3D Anatomical Consistency Features": anatomical3d.analyze(filepath),
        "Micro-Expression Timing Features": micro_expression.analyze(filepath),
    }

    verdict = compute_verdict(results)

    return render_template('index.html', results=results, verdict=verdict)


def compute_verdict(results):
    """Simple heuristic to aggregate module outputs into a final verdict.

    Returns a dict: { 'label': 'AI detected'|'Likely authentic', 'score': float }
    """
    suspicious_keywords = [
        'detected', 'inconsistent', 'low', 'simulated', 'fake', 'forged',
        'tamper', 'mismatch', 'anomal', 'abnormal'
    ]

    suspicious = 0
    checks = 0

    for category, values in results.items():
        if isinstance(values, dict):
            for key, val in values.items():
                checks += 1
                text = str(val).lower()

                # numeric percent like '78%'
                m = re.search(r"(\d{1,3})%", text)
                if m:
                    try:
                        pct = int(m.group(1))
                        if pct < 80:
                            suspicious += 1
                            continue
                    except ValueError:
                        pass

                # decimal score like 0.62
                m2 = re.search(r"(0?\.\d+)", text)
                if m2:
                    try:
                        f = float(m2.group(1))
                        if f < 0.7:
                            suspicious += 1
                            continue
                    except ValueError:
                        pass

                # keyword heuristics
                if any(k in text for k in suspicious_keywords):
                    suspicious += 1

    # avoid division by zero
    score = (suspicious / checks) if checks else 0.0
    label = 'AI detected' if score >= 0.5 else 'Likely authentic'

    return {'label': label, 'score': round(score, 2)}

if __name__ == '__main__':
    app.run(debug=True)
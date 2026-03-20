from flask import Flask, render_template, request, redirect, url_for
import os
import random

app = Flask(__name__)
UPLOAD_FOLDER = 'uploads'
app.config['UPLOAD_FOLDER'] = UPLOAD_FOLDER

if not os.path.exists(UPLOAD_FOLDER):
    os.makedirs(UPLOAD_FOLDER)

@app.route('/')
def home():
    return render_template('index.html')

@app.route('/analyze', methods=['POST'])
def analyze():
    file = request.files['video']

    if file.filename == '':
        return redirect('/')

    filepath = os.path.join(app.config['UPLOAD_FOLDER'], file.filename)
    file.save(filepath)

    # 🔥 Dummy AI logic (you can replace with real model later)
    confidence = random.randint(50, 95)

    if confidence >= 80:
        result = "Authentic"
        color = "green"
        symbol = "✔"
    else:
        result = "AI Detected"
        color = "red"
        symbol = "✖"

    # Dummy forensic values
    resolution = "1920 x 1080"
    fps = 24
    duration = "10 seconds"
    size = "5 MB"

    return render_template(
        'result.html',
        result=result,
        confidence=confidence,
        color=color,
        symbol=symbol,
        resolution=resolution,
        fps=fps,
        duration=duration,
        size=size
    )

if __name__ == '__main__':
    app.run(debug=True)
from flask import Flask, request, jsonify
import pytesseract
from PIL import Image
import os

app = Flask(__name__)

@app.route('/extract_shifts', methods=['POST'])
def extract_shifts():
    image = request.files['image']
    worker = request.form.get('worker', '')

    path = f'/tmp/{image.filename}'
    image.save(path)

    text = pytesseract.image_to_string(Image.open(path))
    os.remove(path)

    lines = [line.strip() for line in text.split('\n') if line.strip()]
    matched = [line for line in lines if worker.lower() in line.lower()]

    return jsonify({
        "worker": worker,
        "lines": matched
    })

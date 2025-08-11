#flask api
from flask import Flask, request, jsonify, render_template
from transformers import pipeline
from PIL import Image
import io
from gtts import gTTS
import os
import time

app = Flask(__name__)

AUDIO_PATH = "static/audio"
os.makedirs(AUDIO_PATH, exist_ok=True)

# Load image classification model
classifier = pipeline("image-classification", model="google/vit-base-patch16-224")

@app.route("/")
def index():
    return render_template("index.html")

@app.route("/classify/", methods=["POST"])
def classify():
    try:
        file = request.files["file"]
        image = Image.open(io.BytesIO(file.read())).convert("RGB")
        results = classifier(image)
        top3 = {res['label']: res['score'] for res in results[:3]}
        return jsonify({"predictions": top3})
    except Exception as e:
        return jsonify({"error": str(e)}), 500

@app.route("/voice", methods=["GET", "POST"])
def voice():
    audio_file = None
    timestamp = str(int(time.time()))  # for cache busting
    if request.method == "POST":
        text = request.form.get("text")
        if text:
            tts = gTTS(text)
            filename = f"output_{timestamp}.mp3"
            filepath = os.path.join(AUDIO_PATH, filename)
            tts.save(filepath)
            audio_file = f"/{filepath}"
    return render_template("voice.html", audio_file=audio_file, time=timestamp)

if __name__ == "__main__":
    app.run(debug=True)

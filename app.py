from flask import Flask, render_template, request
import tensorflow as tf
import numpy as np
from PIL import Image
import os

app = Flask(__name__)

# ===== LOAD MODEL (FIXED) =====
try:
    model = tf.keras.models.load_model("model/my_model")
    print("Model loaded successfully")
except Exception as e:
    print(f"❌ Error loading model: {e}")
    model = None

# ===== LOAD LABELS =====
try:
    with open("model/labels.txt", "r") as f:
        labels = [line.strip() for line in f.readlines()]
    print(f" Loaded {len(labels)} labels")
except Exception as e:
    print(f"❌ Error loading labels: {e}")
    labels = []

# ===== PREDICTION FUNCTION =====
def predict_breed(img_path):
    if model is None:
        return None, 0.0

    img = Image.open(img_path).convert("RGB")
    img = img.resize((224, 224))

    img_array = np.array(img) / 255.0
    img_array = np.expand_dims(img_array, axis=0)

    prediction = model.predict(img_array)

    confidence = np.max(prediction)
    index = np.argmax(prediction)

    # Safety check
    if confidence < 0.7:
        return "Not a cattle image ❌", confidence

    return labels[index], confidence

# ===== HOME ROUTE =====
@app.route("/", methods=["GET", "POST"])
def index():
    breed = None
    confidence = None

    if request.method == "POST":
        file = request.files.get("image")

        if file:
            os.makedirs("static", exist_ok=True) 
            img_path = os.path.join("static", "uploaded.jpg")

            file.save(img_path)

            breed, confidence = predict_breed(img_path)

    return render_template("index.html", breed=breed, confidence=confidence)

# ===== QUIZ ROUTE =====
@app.route("/quiz")
def quiz():
    breed = request.args.get("breed")
    return render_template("quiz.html", breed=breed)

# ===== RUN =====
if __name__ == "__main__":
    app.run(debug=True)
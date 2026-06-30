import tensorflow as tf
import numpy as np
from tensorflow.keras.preprocessing import image
import os

IMG_SIZE = (224, 224)

# Load model (NEW WAY ✅)
model = tf.keras.models.load_model("model/my_model")

# Load labels
with open("model/labels.txt", "r") as f:
    class_names = [line.strip() for line in f.readlines()]

# Image path
img_path = "images/103.jpg"

# Check file exists
if not os.path.exists(img_path):
    print("❌ Image not found")
    exit()

# Load image
img = image.load_img(img_path, target_size=IMG_SIZE)
img_array = image.img_to_array(img)
img_array = np.expand_dims(img_array, axis=0)
img_array = img_array / 255.0

# Predict
predictions = model.predict(img_array)

confidence = np.max(predictions)
predicted_index = np.argmax(predictions)
predicted_class = class_names[predicted_index]

# Output
if confidence < 0.7:
    print("❌ Not a cattle image")
else:
    print(f"🐄 Predicted Breed: {predicted_class}")
    print(f"✅ Confidence: {confidence * 100:.2f}%")
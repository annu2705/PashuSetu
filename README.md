# PashuSetu
### A Smart Livestock Management Application

PashuSetu is an AI-powered livestock management platform that helps identify cattle breeds from images using computer vision and deep learning. It is designed to support farmers, veterinarians, and agri-tech users with a simple and reliable web-based experience.

---

## 🚀 Key Features
- Image-based cattle breed identification using a custom CNN model
- Multi-class prediction with confidence-based filtering
- Easy-to-use web interface for image upload and result display
- Practical solution for livestock monitoring and breed recognition

---

## 🧠 Model Overview
- Custom 3-layer Convolutional Neural Network (CNN)
- Architecture: Conv2D with 32 → 64 → 128 filters
- Input size: 224 × 224 RGB images
- Optimizer: Adam
- Output: Softmax-based multi-class prediction
- Confidence threshold: 70% and above for reliable results

---

## 🛠 Tech Stack
- **Programming Language:** Python
- **Deep Learning:** TensorFlow, Keras
- **Computer Vision:** NumPy, PIL
- **Web Framework:** Flask
- **Frontend:** HTML, CSS

---

## ⚙️ How It Works
1. A user uploads a cattle image through the web interface
2. The image is preprocessed and resized to the model input size
3. The trained CNN predicts the breed
4. The predicted breed and confidence score are displayed

---

## ▶️ How to Run the Project
```bash
git clone https://github.com/annu2705/PashuSetu.git
cd PashuSetu
pip install -r requirements.txt
python app.py
```

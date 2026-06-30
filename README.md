# PashuSetu
### A Smart Livestock Management Application

Maintained by annu2705.

PashuSetu is an AI-powered livestock management application that uses computer vision and deep learning to identify cattle breeds from images. The system is designed to support farmers, veterinarians, and agri-tech platforms by providing quick and reliable breed classification through an easy-to-use web interface.

---

## 🚀 Key Features
- Image-based cattle breed identification using a custom CNN model
- Multi-class breed classification with confidence-based prediction filtering
- User-friendly web interface for image upload and real-time results
- Designed with practical agri-tech and livestock management use cases in mind

---

## 🧠 Model Overview
- Custom 3-layer Convolutional Neural Network (CNN)
- Architecture: Conv2D (32 → 64 → 128 filters)
- Input size: 224 × 224 RGB images
- Optimizer: Adam
- Output: Softmax-based multi-class prediction
- Confidence threshold (≥70%) to ensure reliable outputs

---

## 🛠 Tech Stack
- **Programming Language:** Python
- **Deep Learning:** TensorFlow, Keras
- **Computer Vision:** NumPy, PIL
- **Web Framework:** Flask
- **Frontend:** HTML, CSS

---

## ⚙️ How It Works
1. User uploads a cattle image through the web interface
2. Image is preprocessed and resized to model input dimensions
3. Trained CNN predicts the cattle breed
4. Prediction is displayed along with confidence score

---

## ▶️ How to Run the Project
```bash
git clone https://github.com/annu2705/PashuSetu.git
cd PashuSetu
pip install -r requirements.txt
python app.py
```

# Khoj AI

<div align="center">
  <img src="https://img.shields.io/badge/Khoj%20AI-Missing%20Person%20Finder-blue?style=for-the-badge&logo=searchengin&logoColor=white" alt="Khoj AI Banner"/>
  <br/>
  <h3>🔍 Khoj AI</h3>
  <p><strong>Reuniting Families. Restoring Hope.</strong></p>
  <p>An advanced multi-platform AI system for finding missing persons using deep learning face recognition, age progression, and intelligent automation.</p>
</div>

## 📖 Overview
Khoj AI is an advanced multi-platform application designed to assist in finding missing persons and reuniting them with their families. Leveraging state-of-the-art deep learning face recognition, age progression, social handle verification, and AI-powered chatbot technologies, Khoj AI provides a robust and user-friendly solution for authorities, NGOs, and communities.

## ✨ Features
- 🎯 Live Face Detection & Recognition
  Detect faces in real-time or from uploaded images and identify individuals with high accuracy using InsightFace models.
- 👴 Age Progression Visualization
  Generate simulated aged versions of input photos to aid the search process over time.
- 🔎 Social Handle Availability Checker
  Verify username availability across Twitter, Instagram, and GitHub to aid identity verification and outreach.
- 🤖 Smart Chatbot Interface
  Frontend-embedded interactive assistant trained to answer user queries and support the application workflow.
- 📱 Cross-Platform Access
  Responsive React.js web frontend and a Flutter mobile app for seamless accessibility on any device.
- 📊 Statistical Analysis Dashboard
  Visualize and analyze missing person data trends with dynamic, real-time charts.

## 🧠 Architecture Overview
```text
Khoj AI
├── 🖥️ Backend         → FastAPI + InsightFace (Face Detection, Recognition, Liveness, Social Checks)
├── 🌐 Frontend        → React.js + TypeScript + Tailwind CSS (UI, Chatbot, Analytics, API Integration)
└── 📲 Mobile App      → Flutter (Full Feature Parity with Web Frontend)
```

### Detailed Stack
#### Backend
- FastAPI for high-performance REST APIs
- InsightFace models for face detection, recognition, and liveness detection
- Social handle availability checks via HTTP scraping/APIs

#### Frontend
- React.js + TypeScript + Tailwind CSS
- Embedded AI chatbot interface
- Statistical analysis dashboard with dynamic charts
- Full integration with all backend APIs

#### Mobile
- Flutter SDK replicating full frontend features for iOS and Android

## 📦 Dataset
This project uses the Kaggle Face Recognition Dataset containing diverse facial images and metadata such as:
- 🧑 Age
- ⚧ Gender
- 🪪 Identity information

Used for training and validating face recognition models.

## 🚀 Getting Started
### Prerequisites
Make sure you have the following installed:
- 🐍 Python 3.8+
- 🟢 Node.js 14+
- 📲 Flutter SDK (for mobile app)
- 🔧 Git

### 🔧 Backend Setup
```bash
git clone https://github.com/your-repo-link.git
cd backend
pip install -r requirements.txt
uvicorn app.main:app --reload
```
Backend runs at http://localhost:8000 by default.

### 🌐 Frontend Setup
```bash
cd frontend
npm install
npm run dev
```
Frontend runs at http://localhost:3000 by default.

### 📲 Mobile App Setup
```bash
cd mobile
flutter pub get
flutter run
```
Run the app after connecting a device or emulator.

## 🛠️ Usage
- 🌐 Open the app — Access the frontend via your browser at http://localhost:3000
- 📸 Face Recognition — Upload images or use your webcam for live face recognition
- 🔍 Social Handle Check — Verify username availability across major platforms
- 🤖 Chatbot — Use the embedded chatbot for assistance and FAQs
- 👴 Age Progression — Upload a photo to generate a simulated aged image
- 📊 Dashboard — Explore statistical dashboards for insight into missing persons data

## 🔮 Future Improvements
- 🔄 Integration with automated workflow engines (e.g., n8n) for AI model orchestration
- 🌍 Multi-language support and accessibility enhancements
- 🛡️ Deepfake and spoof detection for enhanced security
- 🗄️ Expanded datasets and law enforcement database integration

## 🤝 Contributing
Contributions are welcome and appreciated! Here's how you can help:
1. Fork the repository
2. Create a new branch (`git checkout -b feature/your-feature-name`)
3. Commit your changes (`git commit -m 'Add: your feature description'`)
4. Push to the branch (`git push origin feature/your-feature-name`)
5. Open a Pull Request

Please make sure your code follows the existing style and includes appropriate documentation.

## 📄 License
This project is licensed under the MIT License — see the LICENSE file for details.

## 🙏 Acknowledgements
- InsightFace — State-of-the-art face AI models
- Kaggle Face Recognition Dataset — Training & validation data
- Shweta Ma'am & Rishit Sir — Trainers and mentors at Skillify Me
- Perplexity AI — Research assistance

## 📬 Contact
For questions or contributions, please use GitHub Issues or Pull Requests.

<div align="center">
  <p>Made with ❤️ to bring families back together</p>
  <p>⭐ Star this repo if you find it helpful!</p>
</div>

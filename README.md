# 📰 Fake News Detector (Pretrained Model)

This project detects whether a news article is **Real** or **Fake** using a machine learning model trained on the Kaggle *Fake and Real News Dataset*.  
✅ **Pretrained model included** — no need to retrain.

## 🚀 Features
- Predicts Fake vs. Real news instantly  
- Simple **Flask web interface**  
- **~99% accuracy** on test dataset  
- Lightweight and easy to run locally  

## 🛠 How to Run Locally

1. **Clone this repository:**
```bash
git clone https://github.com/pavanimocharla/Naman-Digital-Internship.git
cd Naman-Digital-Internship

2.Create and activate a virtual environment:
python -m venv .venv
.\.venv\Scripts\activate   # Windows
# or
source .venv/bin/activate  # Mac/Linux

3.Install Dependencies
pip install -r requirements.txt

4.Run the Flask App
python app.py

5.Open your browser and go to:
http://127.0.0.1:5000


📊 Model Details
Vectorization: TF-IDF
Classifier: Passive-Aggressive Classifier
Accuracy: ~99% on test set
Dataset: Fake and Real News Dataset – Kaggle

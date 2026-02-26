# AI-Based Automated Test Case Generator

This project uses NLP (spaCy) to automatically generate structured test cases from natural language requirements.

## Features

- Intent Classification
- Custom Named Entity Recognition
- Hybrid Rule Enhancement
- Multi-template Test Case Generation
- Ranking Algorithm
- Selenium Automation (Advanced)
- FastAPI Backend
- Streamlit Frontend

---

## Installation

### 1. Clone the repository

git clone https://github.com/YOUR_USERNAME/AI_TestCase_Generator.git

cd AI_TestCase_Generator

### 2. Create virtual environment

python -m venv venv

Windows:
venv\Scripts\activate

### 3. Install dependencies

pip install -r requirements.txt

python -m spacy download en_core_web_sm

### 4. Train Models

cd backend/nlp
python train_intent.py
python train_ner.py

### 5. Run Backend

uvicorn backend.main:app --reload

### 6. Run Frontend

cd ../frontend
streamlit run app.py
https://the-internet.herokuapp.com/login

---

## Access

Backend API:
http://127.0.0.1:8000/docs

Frontend:
http://localhost:8501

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

# AI-Based Automated Test Case Generator

## Overview
This project converts natural language software requirements into structured test cases and automatically executes them using Selenium WebDriver.

## Architecture
User Requirement → Intent Classification → NER → Test Case Generation → Smart Selenium Execution

## Technologies Used
- Python
- FastAPI
- spaCy (NLP)
- Selenium WebDriver
- Streamlit
- ChromeDriver

## Features
- Intent classification (6 functional intents)
- Named entity recognition
- Dynamic test case generation
- Intelligent locator detection
- Automated web execution
- Execution reporting

## How to Run

1. Activate virtual environment
2. Start backend:
   uvicorn backend.main:app --reload
3. Start frontend:
   streamlit run frontend/app.py
4. Enter requirement and execute
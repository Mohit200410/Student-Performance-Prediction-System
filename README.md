
# 🎓 Student Performance Prediction System

An end-to-end Machine Learning system that predicts student academic performance (Pass/Fail) based on behavioral and academic indicators such as attendance, quiz scores, assignments, and study hours.

This project demonstrates a complete **ML + MLOps + API + Dashboard pipeline** suitable for real-world ed-tech applications.

---


---

## 📌 Problem Statement

Educational institutions struggle to identify students who are at risk of failing early in the semester. Manual tracking is inefficient and reactive.

This system solves that by:
- Predicting student performance early
- Identifying at-risk students
- Supporting data-driven interventions

---

## 🧠 Solution Overview

We built a machine learning system that:
- Learns patterns from student data
- Predicts pass/fail outcome
- Displays risk probability
- Provides a simple UI dashboard for interaction

---

## 🏗️ System Architecture
```
Student Data
↓
Data Preprocessing
↓
Feature Engineering
↓
ML Model (XGBoost)
↓
FastAPI Inference Service
↓
Streamlit Dashboard UI

```

---

## 📊 Features Used

- Attendance percentage
- Quiz average
- Assignment average
- Study hours per week
- Midterm score

---

## 🤖 Machine Learning Models Used

- Logistic Regression (Baseline)
- Random Forest
- XGBoost (Final Model)

---

## 📈 Model Output

- Prediction: Pass / Fail
- Risk Probability (0 to 1)
- Performance Insights

---

## 🛠️ Tech Stack

### 🐍 Backend
- Python
- FastAPI
- Scikit-learn
- XGBoost
- Joblib

### 📊 Data & ML
- Pandas
- NumPy
- Scikit-learn

### 🎨 Frontend
- Streamlit (Dashboard UI)

### ⚙️ Tools
- Git & GitHub
- Uvicorn
- Jupyter Notebook

---

## 📁 Project Structure
```
Student-Performance-Prediction/
│
├── data/
│   └── students.csv
│
├── notebooks/
│   ├── 01_ingest.py
│   ├── 02_eda.py
│
├── src/
│   ├── pipeline.py
│   ├── train.py
│   ├── evaluate.py
│
├── models/
│   └── student_model.pkl
│
├── outputs/
│   ├── metrics.json
│
├── images/
│   └── dashboard.png
│
├── serving/
│   └── app.py (FastAPI)
│
├── web/
│   └── Next.js app
├── .gitignore
├── streamlit_app.py│
├── requirements.txt
└── README.md
```

📊 Streamlit Dashboard Features
```
Interactive sliders for input
Real-time prediction
Risk probability meter
Performance insights
Color-coded risk levels
```
📉 Business Impact
```
Early identification of at-risk students
Improved academic performance tracking
Data-driven intervention strategies
Reduced dropout rates
```
🔮 Future Improvements
```
Add SHAP explainability
Deploy on cloud (AWS / Render)
Add real-time database (PostgreSQL)
Student batch upload system
Advanced analytics dashboard
```
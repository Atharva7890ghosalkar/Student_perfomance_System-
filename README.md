🎓 Student Performance Prediction System
📌 Project Overview

The Student Performance Prediction System is a Machine Learning–based web application that predicts whether a student is likely to PASS or FAIL based on key academic and behavioral factors.

The system combines:

Data preprocessing & ML model training
Flask backend
Modern animated web UI
This project demonstrates a complete end-to-end ML workflow, from dataset to deployment-ready application.

🎯 Objective
To predict student academic performance (Pass/Fail) using historical academic data and behavioral indicators such as:
Internal exam scores
Study time
Attendance
Previous failures

This helps educational institutions identify at-risk students early and take corrective actions.

📂 Dataset Used
Student Performance Dataset (Kaggle / UCI ML Repository)

The dataset contains real student academic records including demographics, study habits, exam scores, and attendance.

🧠 Machine Learning Approach
✔ Model Used
Logistic Regression
Supervised binary classification (Pass / Fail)

✔ Why Logistic Regression?
Interpretable
Efficient for small-to-medium datasets
Suitable for binary outcomes

🔄 Project Workflow

Load Dataset
Select Important Features
Encode categorical values
Split data (Train / Test)
Train ML model
Save trained model (.pkl)
Load model in Flask app
Take user input from UI
Predict Pass / Fail
Display result on web interface

🧾 Input Parameters (IP) – Meaning & Importance
📘 Age

Student’s age in years

Helps identify maturity level and learning stage

📘 Study Time

Represents weekly study hours category:

Value	Meaning
1	Less than 2 hours
2	2 – 5 hours
3	5 – 10 hours
4	More than 10 hours

More study time generally increases the probability of passing.

❌ Past Failures
Number of subjects failed in previous years
Values: 0 – 3
Value	Meaning
0	No past failures
1–3	Academic difficulty history

More failures → higher risk of failing again.

🕒 Absences

Total number of classes missed
High absences negatively impact performance

📊 G1 Score

First internal assessment score
Conducted in the first half of the academic year
Range: 0 – 20
Indicates early academic performance

📊 G2 Score

Second internal / mid-term assessment score
Conducted after G1
Range: 0 – 20
Strong predictor of final result

⚠️ G1 and G2 together are the strongest indicators of final performance

🎯 Target Variable
Pass / Fail

1 → PASS
0 → FAIL
Prediction is based on a learned decision boundary from historical data.

🖥️ Web Application (Frontend + Backend)
Backend

Flask (Python)
Loads trained ML model (student_model.pkl)
Handles prediction requests
Returns results to UI
Frontend
HTML + CSS
Modern animated card-based UI
User-friendly input fields
Displays prediction result clearly

🧪 Example Prediction Logic

If a student:
Has high G1 & G2 scores
Low absences
No past failures
Adequate study time

➡️ Model predicts PASS

If a student:
Has low internal scores
High absences
Multiple past failures

➡️ Model predicts FAIL

🛠️ Tech Stack
Python
Pandas
NumPy
Scikit-learn
Flask
HTML
CSS
Joblib
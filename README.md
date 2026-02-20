# Student Performance Prediction

This project analyzes the factors that influence students' academic performance and predicts final grades using machine learning models.

The goal is to understand how study habits, lifestyle, and socio-demographic factors affect academic success.

---

## Project Objectives

- Analyze relationships between lifestyle and academic performance  
- Predict final grades (G3) using machine learning  
- Identify the most influential factors affecting student success  
- Provide interpretable insights from the models  

---

## Dataset

The dataset contains student information including:

- study time
- past class failures
- absences
- health status
- alcohol consumption
- free time and travel time
- parental education
- demographic attributes

Target variable:

**G3 → final grade**

---

## Exploratory Data Analysis

Initial analysis was performed to understand:

- distribution of final grades  
- relationships between study time and performance  
- correlations between lifestyle factors and grades  

Key observations:

- Study time has a weak positive relationship with grades  
- Absences and past failures negatively impact performance  
- Academic performance is influenced by multiple factors  

---

## Machine Learning Models

### Linear Regression

Used as a baseline model to predict final grades.

**Performance:**

- MAE ≈ 3.39  
- R² ≈ 0.14  

The model captures the general trend but has limited predictive power.

---

### Random Forest Regressor

A tree-based ensemble model was used to capture non-linear relationships and determine feature importance.

This model helps identify the most influential factors affecting student performance.

---

## Feature Importance Insights

The most influential factors include:

- absences  
- past failures  
- health status  
- alcohol consumption  
- study time  

These results show that academic success is shaped by both study habits and lifestyle choices.

---

## Model Evaluation

Model predictions show a positive relationship with actual grades, but prediction errors are dispersed.

This indicates:

- moderate predictive performance  
- presence of additional unobserved factors affecting grades  

---

## What This Project Demonstrates

This project demonstrates the ability to:

- perform exploratory data analysis  
- build and evaluate machine learning models  
- interpret model results  
- extract actionable insights from data  

---

## Technologies Used

- Python  
- Pandas  
- NumPy  
- Matplotlib & Seaborn  
- Scikit-learn  
- Jupyter Notebook  

---

## Future Improvements

- Hyperparameter tuning  
- Testing additional models  
- Feature engineering  
- Building an interactive dashboard  

---
## ▶️ How to Run

Follow these steps to run the project locally:

### 1️⃣ Clone the repository
```bash
git clone https://github.com/aleynaozdogann/student-performance-mini-analysis.git
cd student-performance-mini-analysis


## Author

Aleyna Özdoğan  

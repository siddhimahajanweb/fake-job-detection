# 🔍 Fake Job Posting Detection Using NLP & Machine Learning

## 📌 Project Overview

An NLP and Machine Learning-based system designed to identify fraudulent job postings and distinguish them from legitimate employment opportunities.

The project analyzes job posting information such as company profiles, salary ranges, job requirements, benefits, location, descriptions and industry to detect potentially fake job advertisements.

The objective is to help job seekers identify suspicious job opportunities and reduce the risk of employment-related fraud.

## 🎯 Business Problem

Online job platforms contain both genuine and fraudulent job advertisements.

Fake job postings can mislead job seekers, waste their time and potentially expose them to financial scams and personal data theft.

This project uses Natural Language Processing and Machine Learning to automatically classify job postings as:

- **Legitimate:** Genuine job opportunities.
- **Fraudulent:** Potentially fake or suspicious job postings.

## 📂 Dataset

- Approximately 16000 job posting records (as described in the project).
- Includes job descriptions, company profiles, salary ranges, requirements, benefits, locations and industry information.
- Contains information used to identify fraudulent and legitimate postings.

## ⚙️ Project Workflow

1. **Data Collection:** Load and inspect job posting data.
2. **Data Cleaning:** Handle missing values and prepare textual information.
3. **Text Preprocessing:** Convert text to lowercase, remove punctuation and eliminate English stopwords.
4. **Feature Extraction:** Apply CountVectorizer to transform text into numerical features.
5. **Model Training:** Train machine learning classification models.
6. **Prediction:** Classify job postings as legitimate or fraudulent.
7. **Evaluation:** Evaluate model performance using classification metrics.

## 🤖 Machine Learning Algorithms

**1. Logistic Regression**

- Used for binary classification.
- Applied balanced class weights to address class imbalance.

**2. Random Forest**

- Used as an additional classification model.
- Combines multiple decision trees to improve classification performance.

## 📊 Model Evaluation

The models are evaluated using:

- Accuracy
- Precision
- Recall
- F1-Score
- Confusion Matrix

Reported project results (verify against your final evaluation):

- Overall Accuracy: 98%
- Fraudulent Class Recall: 84%

## 🛠️ Technologies Used

- Python
- Pandas
- NumPy
- Scikit-learn
- NLP
- CountVectorizer
- Logistic Regression
- Random Forest
- Matplotlib
- Seaborn
- Jupyter Notebook

## 💡 Business Impact

- Helps identify potentially fraudulent job advertisements.
- Supports safer online job searching.
- Reduces the risk of misleading employment opportunities.
- Demonstrates how NLP and Machine Learning can solve real-world classification problems.

## 📸 Project Screenshots

### nlp Preview
![nlp](fakejob.png)

### Confusion Matrix
![Confusion Matrix](fakejob2png.png)
## 👩‍💻 Author

**Siddhi Balaji Mahajan**

Aspiring Data Analyst | Machine Learning | Python | SQL | NLP

# Loan Approval Prediction System

## Overview

The Loan Approval Prediction System is a Machine Learning project that predicts whether a loan application is likely to be approved based on applicant information such as income, loan amount, credit history, education, and property area.

The project uses a Random Forest Classifier and provides predictions through an interactive Streamlit web application.

---

## Features

* Data preprocessing and cleaning
* Missing value handling
* Categorical data encoding
* Random Forest classification model
* Hyperparameter tuning
* Feature importance analysis
* Loan approval prediction
* Approval probability score
* Interactive Streamlit user interface

---

## Dataset

The dataset contains loan applicant information including:

* Gender
* Married
* Dependents
* Education
* Self Employed
* Applicant Income
* Coapplicant Income
* Loan Amount
* Loan Amount Term
* Credit History
* Property Area
* Loan Status (Target Variable)

Dataset Size:

* 614 records
* 13 columns

Target Variable:

* Y = Loan Approved
* N = Loan Rejected

---

## Technologies Used

* Python
* Pandas
* NumPy
* Scikit-learn
* Joblib
* Streamlit

---

## Machine Learning Workflow

### 1. Data Preprocessing

* Removed unnecessary columns
* Handled missing values
* Encoded categorical variables
* Prepared data for model training

### 2. Model Training

Models considered:

* Random Forest Classifier

Hyperparameters:

* n_estimators = 300
* max_depth = 8
* min_samples_split = 5
* min_samples_leaf = 2

### 3. Model Evaluation

Performance Metrics:

* Accuracy: 78.86%
* Precision
* Recall
* F1-Score
* Confusion Matrix

### 4. Feature Importance

Top influential features:

1. Credit History
2. Applicant Income
3. Loan Amount
4. Coapplicant Income

Credit History was identified as the most important feature affecting loan approval decisions.

---

## Project Structure

```text
Loan-Approval-Prediction/
│
├── data/
│   └── loan_data.csv
│
├── notebooks/
│   └── loan_prediction.ipynb
│
├── loan_model.pkl
├── app.py
├── predict.py
├── requirements.txt
└── README.md
```

---

## Installation

Clone the repository:

```bash
git clone <repository-url>
cd Loan-Approval-Prediction
```

Install dependencies:

```bash
pip install -r requirements.txt
```

---

## Run the Application

Start the Streamlit application:

```bash
streamlit run app.py
```

The application will open in your browser.

---

## Sample Prediction

Input:

* Gender: Male
* Married: Yes
* Applicant Income: 5000
* Coapplicant Income: 1500
* Loan Amount: 120
* Credit History: 1
* Property Area: Urban

Output:

* Loan Approved
* Approval Probability Score

---



## Author

Ajinkya Shinde


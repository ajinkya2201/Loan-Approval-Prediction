import streamlit as st
import joblib
import pandas as pd



model = joblib.load("loan_model.pkl")
st.set_page_config(
    page_title="Loan Approval Predictor",
    page_icon="🏦",
    layout="centered"
)

st.title("🏦 Loan Approval Prediction System")

st.markdown(
    "Predict whether a loan application is likely to be approved using a Random Forest Machine Learning model."
)


gender = st.selectbox(
    "Gender",
    ["Female","Male"]
    )

married = st.selectbox(
    "Married",
    ["No","Yes"]
    )

dependents = st.selectbox(
    "Dependents",
    [0, 1, 2, 3]
)

education = st.selectbox(
    "Education",
    ["Graduate", "Not Graduate"]
)

self_employed = st.selectbox(
    "Self Employed",
    ["No", "Yes"]
)

applicant_income = st.number_input(
    "Applicant Income",
    min_value=0
)

coapplicant_income = st.number_input(
    "Coapplicant Income",
    min_value=0
)

loan_amount = st.number_input(
    "Loan Amount",
    min_value=0
)

loan_term = st.number_input(
    "Loan Amount Term",
    min_value=0
)

credit_history = st.selectbox(
    "Credit History",
    [0, 1]
)


property_area = st.selectbox(
    "Property Area",
    ["Rural", "Semiurban", "Urban"]
)

if st.button("Predict"):

    gender_val = 1 if gender == "Male" else 0

    married_val = 1 if married == "Yes" else 0

    education_val = 1 if education == "Not Graduate" else 0

    self_employed_val = 1 if self_employed == "Yes" else 0

    area_map = {
        "Rural": 0,
        "Semiurban": 1,
        "Urban": 2
    }

    property_area_val = area_map[property_area]

    input_data = pd.DataFrame({
        'Gender': [gender_val],
        'Married': [married_val],
        'Dependents': [dependents],
        'Education': [education_val],
        'Self_Employed': [self_employed_val],
        'ApplicantIncome': [applicant_income],
        'CoapplicantIncome': [coapplicant_income],
        'LoanAmount': [loan_amount],
        'Loan_Amount_Term': [loan_term],
        'Credit_History': [credit_history],
        'Property_Area': [property_area_val]
    })

    prediction = model.predict(input_data)

    if prediction[0] == 1:
        st.success("✅ Loan Approved")
    else:
        st.error("❌ Loan Rejected")

    with st.sidebar:
        st.header("About")

        st.write(
            """
            Machine Learning Project
            
            Algorithm:
            - Random Forest
            
            Features:
            - Income
            - Loan Amount
            - Credit History
            - Property Area
            - Education
            """
        )


    probability = model.predict_proba(input_data)

    approval_probability = probability[0][1] * 100

    st.metric(
    "Approval Probability",
    f"{approval_probability:.2f}%"
    )


    st.markdown("---")
    st.caption(
        "Built using Python, Scikit-Learn, Pandas and Streamlit"
    )
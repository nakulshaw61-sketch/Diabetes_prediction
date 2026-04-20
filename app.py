import streamlit as st
import joblib
import numpy as np

# Load trained model

model = joblib.load("logistic_diabetes.pkl")  
# make sure your saved model file name matches


# Streamlit Page Config

st.set_page_config(
    page_title="Diabetes Prediction App",
    page_icon="🩺",
    layout="centered"
)

# Title
# -----------------------------
st.title("🩺 Diabetes Prediction System by Nakul")
st.write("Enter patient details below to predict diabetes outcome.")

st.markdown("---")

# Input Fields

pregnancies = st.number_input("Pregnancies", min_value=0, step=1)
glucose = st.number_input("Glucose Level", min_value=0.0)
blood_pressure = st.number_input("Blood Pressure", min_value=0.0)
skin_thickness = st.number_input("Skin Thickness", min_value=0.0)
insulin = st.number_input("Insulin Level", min_value=0.0)
bmi = st.number_input("BMI", min_value=0.0)
diabetes_pedigree = st.number_input("Diabetes Pedigree Function", min_value=0.0)
age = st.number_input("Age", min_value=1, step=1)

# Prediction Button

if st.button("Predict"):

    # Convert inputs into numpy array
    input_data = np.array([[
        pregnancies,
        glucose,
        blood_pressure,
        skin_thickness,
        insulin,
        bmi,
        diabetes_pedigree,
        age
    ]])

    # Prediction
    prediction = model.predict(input_data)

    st.markdown("---")

    # Result
    if prediction[0] == 1:
        st.error("⚠️ The person is likely Diabetic")
    else:
        st.success("✅ The person is likely Non-Diabetic")
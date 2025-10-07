import streamlit as st
import pickle
import numpy as np

# Load model
with open("xgb_tuned_model.pkl", "rb") as f:
    model = pickle.load(f)

st.title("🫀 Cardiovascular Disease Prediction App")

st.markdown("Enter the patient's clinical details below:")

# Example input fields — adjust based on your dataset
age = st.number_input("Age", 18, 100, 45)
sex = st.selectbox("Sex", ["Female", "Male"])
ap_hi = st.number_input("Systolic BP (ap_hi)", 80, 250, 120)
ap_lo = st.number_input("Diastolic BP (ap_lo)", 40, 150, 80)
cholesterol = st.selectbox("Cholesterol", [1, 2, 3])
gluc = st.selectbox("Glucose", [1, 2, 3])
smoke = st.selectbox("Smokes?", [0, 1])
alco = st.selectbox("Alcohol use?", [0, 1])
active = st.selectbox("Physically active?", [0, 1])

if st.button("Predict"):
    # Convert inputs to numpy array (ensure same order as training data)
    sex_val = 1 if sex == "Male" else 0
    X_input = np.array([[age, sex_val, ap_hi, ap_lo, cholesterol, gluc, smoke, alco, active]])

    prediction = model.predict(X_input)[0]
    if prediction == 1:
        st.error("High risk of Cardiovascular Disease ⚠️")
    else:
        st.success("Low risk of Cardiovascular Disease ✅")

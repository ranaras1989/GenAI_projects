import streamlit as st
import joblib
import numpy as np
import os

st.title("🚢 Titanic Survival Predictor")

@st.cache_resource
def load_model():
    path = "model.pkl"
    if not os.path.exists(path):
        st.error("Model file not found!")
        return None
    return joblib.load(path)

model = load_model()

if model is not None:

    pclass = st.selectbox("Pclass", [1, 2, 3])
    sex = st.selectbox("Sex", ["male", "female"])
    age = st.number_input("Age", 1, 80, 25)
    fare = st.number_input("Fare", 0.0, 500.0, 10.0)

    sex = 0 if sex == "male" else 1

    if st.button("Predict"):
        input_data = np.array([[pclass, sex, age, fare]])
        prediction = model.predict(input_data)

        if prediction[0] == 1:
            st.success("🎉 Survived")
        else:
            st.error("💀 Did Not Survive")
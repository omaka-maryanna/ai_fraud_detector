import streamlit as st
import pandas as pd
import requests
import json

st.title("Credit Card Fraud Detector (via FastAPI)")

# Collect inputs for all 30 features
inputs = {}
inputs['Time'] = st.number_input("Time", value=0.0)
for i in range(1, 29):
    inputs[f"V{i}"] = st.number_input(f"V{i}", value=0.0)
inputs['Amount'] = st.number_input("Amount", value=0.0)

if st.button("Predict"):
    url = "http://127.0.0.1:8000/predict"  # FastAPI endpoint
    headers = {"Content-Type": "application/json"}
    
    # Convert inputs to JSON and send POST request
    response = requests.post(url, headers=headers, data=json.dumps(inputs))
    
    if response.status_code == 200:
        result = response.json()
        st.write(f"Prediction: {'Fraud' if result['prediction'] == 1 else 'Legit'}")
        st.write(f"Fraud Probability: {result['fraud_probability']:.2%}")
    else:
        st.write("Error:", response.status_code, response.text)
import streamlit as st
import pandas as pd
import numpy as np

import requests
import time
import os 

API_BASE_URL = os.getenv("API_BASE_URL", "http://localhost:8000")

# Main Area
st.set_page_config(page_title="California Housing Price Prediction", layout="centered", page_icon=":house:")
st.title("🏡 California Housing Price Prediction App")
st.markdown("""**This app predicts house prices based on user input using LR and GB model, 
trained on scikit-learn's california housing dataset.**""")

# Choose model & give model info
model_choice = st.selectbox("Select Prediction Model", 
                            options=["Linear Regression", "Gradient Boosting", "Other*"])

with st.expander("Model Info"):
    if model_choice == "Linear Regression":
        st.markdown("""
        - Model: Linear Regression
        - Trained on 80% of scikit-learn's California Housing Dataset
        - Evaluation (on 100k-scaled data): 0.6575 MSE and 0.4983 R2
        """)
    elif model_choice == "Gradient Boosting":
        st.markdown("""
        - Model: Gradient Boosting
        - Trained on 80% of scikit-learn's California Housing Dataset
        - Evaluation (on 100k-scaled data): 0.4507 MSE and 0.6560 R2
        """)
    else:
        st.markdown("""
        - Model: Other (not implemented yet)
        - Note: This option is a placeholder for future model additions.
        """)

# User inputs ['MedInc' 'AveRooms' 'AveOccup' 'HouseAge']
st.markdown("### Input House Details")

# make a column layout for inputs
col1, col2 = st.columns(2)
with col1:
    med_inc = st.slider("Median Income (in tens of thousands)", min_value=0.0, max_value=15.0, step=0.1, value=3.0)
    ave_rooms = st.number_input("Average Rooms per Household", min_value=0, step=1)
with col2:
    ave_occup = st.number_input("Average Occupants per Household", min_value=0, step=1)
    house_age = st.number_input("House Age (in years)", min_value=0, step=1)

input_data = {
    'MedInc': med_inc,
    'AveRooms': ave_rooms,
    'AveOccup': ave_occup,
    'HouseAge': house_age
}


# Predict button
if st.button("**Predict House Price!**"):
    with st.spinner("Predicting..."):
        time.sleep(1)

        response = requests.post(
            f"{API_BASE_URL}/predict",
            json=input_data,
            params={"model": model_choice}
            )
            
        predicted_price = response.json().get("predicted_house_price", None)   

        if predicted_price is not None: 
            st.markdown(f"### Predicted House Price: **${predicted_price * 100000:,.1f}**")
        else:
            st.error(f"Prediction failed: {response.json().get('detail')}")

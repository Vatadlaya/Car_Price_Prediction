import streamlit as st
import numpy as np
import pickle
 
 
# Load trained linear regression model
model = pickle.load(open('rf_model.pkl', 'rb'))
# Streamlit UI
st.set_page_config(page_title="Used Car Price Predictor", layout="centered")
 
st.title("🚗 Regenesys Used Car Price Prediction App")
st.markdown("Enter the details of the car below to predict its price.")
 
# Input fields
kms = st.number_input("Kilometers Driven", min_value=0, max_value=300000, step=1000)
age = st.number_input("Age of the Car (in years)", min_value=0, max_value=25, step=1)
oprice = st.number_input("Original Price (Rs.)", min_value=500000, max_value=5000000, step=10000)
 
fuel_type = st.selectbox("Fuel Type", ["CNG", "Diesel", "Petrol","Other"])
transmission = st.radio("Transmission", ["Manual", "Automatic"])
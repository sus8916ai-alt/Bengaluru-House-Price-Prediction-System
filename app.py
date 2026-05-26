import streamlit as st
import pandas as pd
import numpy as np
import pickle

model = pickle.load(open('house_price_model.pkl', 'rb'))

st.title("House Price Prediction System")

sqrt = st.number_input("Enter the square footage of the house:")
bhk = st.number_input("Enter the number of bedrooms (BHK):")
bath = st.number_input("Enter the number of bathrooms:")

if st.button("Predict Price"):
    features = pd.DataFrame([[sqrt, bhk, bath]], 
                            columns=['total_sqft', 'bhk', 'bath'])
    predict = model.predict(features)

    st.success(f"The predicted price of the house is: {predict[0]}")
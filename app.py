import streamlit as st
import numpy as np
from model import get_model, get_scaler  # Import from model.py

# Load model and scaler
model = get_model()
scaler = get_scaler()

# Streamlit App UI
st.title('Flight Delay Prediction AI Assistant')

st.write("Enter flight details to predict if there's a delay and by how many minutes.")

air_time = st.number_input('Air Time (minutes)', min_value=1.0, max_value=1000.0, value=200.0, step=1.0)
distance = st.number_input('Distance (miles)', min_value=1.0, max_value=10000.0, value=1500.0, step=1.0)

if st.button('Predict Delay'):
    user_input = np.array([[air_time, distance]])
    user_input_scaled = scaler.transform(user_input)
    prediction = model.predict(user_input_scaled)
    delay_minutes = prediction[0][0]
    delay_flag = prediction[0][1]

    if delay_flag >= 0.5:
        st.error(f'The flight is predicted to be delayed by approximately {delay_minutes:.2f} minutes.')
    else:
        st.success('The flight is predicted to be on time (no delay).')

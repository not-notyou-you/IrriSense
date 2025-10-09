import streamlit as st
from predictor import predict

st.title("NitroSense: Soil Nitrogen Prediction using Random Forest")
st.write("A Random Forest machine learning model designed to predict soil nitrogen levels based on various soil characteristics and environmental parameters. This model helps in estimating soil fertility and supporting better agricultural decision-making..")

# Input features
air_temp = st.number_input('Air Temperature (C)', value=25.0)
wind_speed = st.number_input('Wind Speed (Km/h)', value=10.0)
pressure = st.number_input('Pressure (KPa)', value=101.0)
k = st.number_input('K', value=5.0)
temp_pressure_interaction = air_temp * pressure
k_n_ratio = k / (air_temp + 1e-5)

# Predict button
if st.button('Predict'):
    input_data = [air_temp, wind_speed, pressure, k, temp_pressure_interaction, k_n_ratio]
    result = predict(input_data)
    st.success(f"Predicted Value of N: {result:.2f}")

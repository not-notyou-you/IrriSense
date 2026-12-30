import joblib
import numpy as np

# Load model and scaler
model_rf = joblib.load('./model_rf.pkl')
scaler = joblib.load('./scaler.pkl')

def predict(input_data):
    # Convert the input_data to a 2D array to match the model's input format
    input_data = np.array(input_data).reshape(1, -1)  # Ensure it's a 2D array
    input_scaled = scaler.transform(input_data)  # Scale the input
    prediction = model_rf.predict(input_scaled)  # Predict using the trained model
    return prediction[0]

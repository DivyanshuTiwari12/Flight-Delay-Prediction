import tensorflow as tf
from sklearn.preprocessing import StandardScaler
import joblib
import numpy as np

def get_model():
    """Load and return the trained Keras model."""
    return tf.keras.models.load_model('flight_delay_model.h5')

def get_scaler():
    """Load the scaler or return a mock if not found."""
    try:
        return joblib.load('scaler.pkl')
    except FileNotFoundError:
        print("Warning: Scaler not found. Using mock values (adjust based on your training data).")
        scaler = StandardScaler()
        scaler.mean_ = np.array([200.0, 1500.0])  # Example: mean from training data
        scaler.scale_ = np.array([50.0, 500.0])   # Example: scale from training data
        return scaler

# Optional: If you want to include training logic here, add it as a function
# def train_model(data_path):
#     # Your training code from earlier goes here
#     # ...
#     # model.save('flight_delay_model.h5')
#     # joblib.dump(scaler, 'scaler.pkl')

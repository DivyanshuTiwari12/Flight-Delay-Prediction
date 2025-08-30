# Flight Delay Prediction AI Assistant

![Python](https://img.shields.io/badge/python-3.8%2B-blue)
![License](https://img.shields.io/badge/license-MIT-green)

This project is an AI-powered tool for predicting flight delays using deep learning. It employs a neural network model built with TensorFlow and Keras to forecast delay minutes and the likelihood of a delay based on inputs like air time and distance. The application includes a modular backend for model handling and a user-friendly Streamlit web frontend for interactive predictions.

The model is trained on historical flight data (e.g., US Domestic Flights Delay Prediction dataset from Kaggle) and can be extended for more comprehensive flight scheduling predictions.

## Table of Contents

- [Features](#features)
- [Libraries Used](#libraries-used)
- [Requirements](#requirements)
- [Installation](#installation)
- [Usage](#usage)
- [Project Structure](#project-structure)
- [Training the Model](#training-the-model)
- [Contributing](#contributing)
- [License](#license)

## Features

- Predicts flight delay minutes and delay status using a deep learning model.
- Interactive web interface built with Streamlit for easy input and real-time predictions.
- Modular design separating model logic from the frontend.
- Scalable: Can be extended with more features like weather data integration or full schedule generation.

## Libraries Used

This project relies on the following Python libraries:

- **TensorFlow**: For building and training the deep learning model.
- **Streamlit**: For the web frontend and interactive UI.
- **NumPy**: For numerical operations and array handling.
- **scikit-learn**: For data preprocessing and scaling.
- **joblib**: For saving and loading the scaler.
- **Pandas**: For data loading and manipulation during training.
- **Matplotlib, Seaborn, Plotly** (optional): For exploratory data analysis and visualizations.

Install them via:

## Requirements

- **Python**: Version 3.8 or higher.
- **Hardware**: A machine with sufficient RAM (at least 4GB) for model training; GPU recommended for faster training but not required.
- **Dataset**: For training, download the US Domestic Flights Delay Prediction dataset (2013-2018) from Kaggle and place it in the project directory.

## Installation

1. Clone the repository (if hosted on GitHub):

2. Install the required packages:

3. If training the model, ensure the dataset CSV is available (e.g., `flight_delay_predict.csv`).

4. Download or train the model file (`flight_delay_model.h5`) and scaler (`scaler.pkl`) as described in the training section.

## Usage

1. Ensure `model.py` and `app.py` are in the same directory, along with `flight_delay_model.h5` and `scaler.pkl`.

2. Run the Streamlit app:

3. Open the provided local URL (e.g., http://localhost:8501) in your browser.

4. Enter air time (in minutes) and distance (in miles), then click "Predict Delay" to get the prediction.

Example:
- Air Time: 200 minutes
- Distance: 1500 miles
- Output: Delay prediction with minutes (if delayed) or on-time status.


## Training the Model

To train or retrain the model:

1. Add the training code to `model.py` or run it separately. It loads the dataset, preprocesses data, trains a neural network, and saves the model and scaler.

2. Example training snippet (integrate into `model.py`):

3. Run the training script, then use the saved files in the app.
import pandas as pd
from model_training import train_model
from data_preprocessing import load_data

# Recommend laptops based on user input

def recommend_laptops(user_input, df, model):
    # user_input: dict of features
    # Example: filter by user preferences
    filtered = df.copy()
    for key, value in user_input.items():
        filtered = filtered[filtered[key] == value]
    # Optionally use model for prediction
    return filtered.head(5)

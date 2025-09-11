from sklearn.model_selection import train_test_split
from sklearn.ensemble import RandomForestClassifier
import pandas as pd
from data_preprocessing import load_data

# Example: Predict laptop category (customize as needed)
def train_model(df):
    X = df.drop('Category', axis=1)  # Replace 'Category' with your target column
    y = df['Category']
    X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=42)
    model = RandomForestClassifier()
    model.fit(X_train, y_train)
    return model

if __name__ == "__main__":
    df = load_data("../laptops.csv")
    model = train_model(df)

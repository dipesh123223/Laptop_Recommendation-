import pandas as pd

# Load data
def load_data(path):
    df = pd.read_csv(path)
    # Drop missing values
    df = df.dropna()
    # Encode categorical columns
    categorical_cols = df.select_dtypes(include=['object']).columns.drop('Category')
    df_encoded = pd.get_dummies(df, columns=categorical_cols)
    return df_encoded

if __name__ == "__main__":
    df = load_data("../laptops.csv")
    print(df.head())

import pandas as pd
from sklearn.linear_model import LinearRegression
import joblib
import os

def train_model(path="data/processed/cleaned_data.csv"):
    df = pd.read_csv(path)

    X = df[["Year"]]
    y = df["Temperature"]

    model = LinearRegression()
    model.fit(X, y)

    os.makedirs("models", exist_ok=True)
    joblib.dump(model, "models/climate_model.pkl")

    print("Model trained and saved!")

def predict(year):
    model = joblib.load("models/climate_model.pkl")
    return model.predict([[year]])[0]

if __name__ == "__main__":
    train_model()
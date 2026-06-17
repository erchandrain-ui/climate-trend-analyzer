import pandas as pd
import os

os.makedirs("data/processed", exist_ok=True)

df = pd.read_csv("data/raw/climate_data.csv")
df = df.dropna()

df.to_csv("data/processed/cleaned_data.csv", index=False)

print("Data cleaned!")
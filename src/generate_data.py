import pandas as pd
import numpy as np
import os

os.makedirs("data/raw", exist_ok=True)
os.makedirs("data/processed", exist_ok=True)

years = np.arange(1990, 2026)

df = pd.DataFrame({
    "Year": years,
    "Temperature": np.random.normal(26, 1, len(years)) + (years - 1990) * 0.03,
    "CO2": np.random.normal(350, 5, len(years)) + (years - 1990) * 1.5
})

df.to_csv("data/raw/climate_data.csv", index=False)

print("Raw data generated!")
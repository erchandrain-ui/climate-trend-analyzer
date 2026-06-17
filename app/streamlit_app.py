import streamlit as st
import pandas as pd
import joblib
import numpy as np
import matplotlib.pyplot as plt

st.title("🌍 Climate Trend Analyzer")

# Load data
df = pd.read_csv("data/processed/cleaned_data.csv")

st.subheader("📊 Dataset")
st.dataframe(df)

# Temperature trend
st.subheader("🌡️ Temperature Trend")
fig, ax = plt.subplots()
ax.plot(df["Year"], df["Temperature"])
st.pyplot(fig)

# CO2 trend
st.subheader("🌍 CO2 Trend")
fig2, ax2 = plt.subplots()
ax2.plot(df["Year"], df["CO2"], color="red")
st.pyplot(fig2)

# Load model
model = joblib.load("models/climate_model.pkl")

# Prediction
st.subheader("🔮 Prediction")
year = st.slider("Select Year", 2025, 2050, 2030)

prediction = model.predict(np.array([[year]]))
st.success(f"{year} → {prediction[0]:.2f} °C")
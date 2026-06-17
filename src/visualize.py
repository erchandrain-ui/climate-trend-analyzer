import pandas as pd
import matplotlib.pyplot as plt

def plot_temperature_trend(path="data/processed/cleaned_data.csv"):
    df = pd.read_csv(path)

    plt.figure()
    plt.plot(df["Year"], df["Temperature"])
    plt.title("Temperature Trend Over Years")
    plt.xlabel("Year")
    plt.ylabel("Temperature")
    plt.grid()
    plt.show()

def plot_co2_trend(path="data/processed/cleaned_data.csv"):
    df = pd.read_csv(path)

    plt.figure()
    plt.plot(df["Year"], df["CO2"], color="red")
    plt.title("CO2 Emission Trend")
    plt.xlabel("Year")
    plt.ylabel("CO2 Level")
    plt.grid()
    plt.show()

if __name__ == "__main__":
    plot_temperature_trend()
    plot_co2_trend()
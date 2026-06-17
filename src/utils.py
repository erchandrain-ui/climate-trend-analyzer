import pandas as pd

def load_data(path):
    return pd.read_csv(path)

def summary_stats(df):
    return df.describe()
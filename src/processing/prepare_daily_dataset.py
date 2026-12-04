
import pandas as pd
import os

# Load engineered data
input_file = "data/processed/reliance_daily_features.csv"
output_file = "data/processed/reliance_daily_model_ready.csv"

df = pd.read_csv(input_file)

# Convert date
df["Date"] = pd.to_datetime(df["Date"])

# Sort chronologically
df = df.sort_values("Date").reset_index(drop=True)

# Create next trading day's target
df["Target_Date"] = df["Date"].shift(-1)
df["Target_Next_Day_Close"] = df["Close"].shift(-1)

# Select model features
feature_columns = [
    "Open",
    "High",
    "Low",
    "Close",
    "Volume",
    "Daily_Return",
    "MA_5",
    "MA_10",
    "MA_20",
    "Price_Range",
    "Volatility_20"
]

target_columns = [
    "Target_Date",
    "Target_Next_Day_Close"
]

# Remove rows with missing features or target
df = df.dropna(subset=feature_columns + ["Target_Next_Day_Close"])

# Keep only required columns
df = df[["Date"] + feature_columns + target_columns]

# Save model-ready dataset
os.makedirs("data/processed", exist_ok=True)
df.to_csv(output_file, index=False)

print("DAILY MODEL DATASET PREPARED")
print("Total records:", len(df))
print("Total features:", len(feature_columns))
print("Target: Next trading day's closing price")

print("\nMissing values:")
print(df.isnull().sum())

print("\nFirst 5 records:")
print(df.head())

print("\nSaved file:", output_file)

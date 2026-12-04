
import pandas as pd
import os

# Load cleaned stock data
input_file = "data/processed/reliance_daily_clean.csv"
output_file = "data/processed/reliance_daily_features.csv"

df = pd.read_csv(input_file)

# Convert Date column
df["Date"] = pd.to_datetime(df["Date"])

# Sort by date
df = df.sort_values("Date").reset_index(drop=True)

# Daily percentage return
df["Daily_Return"] = df["Close"].pct_change() * 100

# Moving averages
df["MA_5"] = df["Close"].rolling(window=5).mean()
df["MA_10"] = df["Close"].rolling(window=10).mean()
df["MA_20"] = df["Close"].rolling(window=20).mean()

# Daily price range
df["Price_Range"] = df["High"] - df["Low"]

# Daily volatility (20-day rolling standard deviation of returns)
df["Volatility_20"] = df["Daily_Return"].rolling(window=20).std()

# Save feature dataset
df.to_csv(output_file, index=False)

print("FEATURE ENGINEERING COMPLETED")
print("Total records:", len(df))
print("\nNew features:")
print(df.columns.tolist())

print("\nLast 5 records:")
print(df.tail())

print("\nSaved file:", output_file)

# Feature validation
print("\nFEATURE VALIDATION")

feature_columns = [
    "Daily_Return",
    "MA_5",
    "MA_10",
    "MA_20",
    "Price_Range",
    "Volatility_20"
]

print("\nMissing values in engineered features:")
print(df[feature_columns].isnull().sum())

print("\nFeature statistics:")
print(df[feature_columns].describe())

print("\nChecking invalid values:")
print("Negative price ranges:", (df["Price_Range"] < 0).sum())
print("Negative volatility:", (df["Volatility_20"] < 0).sum())

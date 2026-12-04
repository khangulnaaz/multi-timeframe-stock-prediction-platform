
import pandas as pd
import os

# File paths
input_file = "data/raw/reliance_daily.csv"
output_file = "data/processed/reliance_daily_clean.csv"

# Load raw data
df = pd.read_csv(input_file)

print("Starting stock data preprocessing...")
print("Original records:", len(df))

# Convert Date into datetime
df["Date"] = pd.to_datetime(df["Date"], errors="coerce")

# Remove invalid dates
df = df.dropna(subset=["Date"])

# Sort records by date
df = df.sort_values("Date")

# Remove duplicate dates
df = df.drop_duplicates(subset=["Date"])

# Remove records with invalid price values
price_columns = ["Open", "High", "Low", "Close"]

df = df.dropna(subset=price_columns)

# Validate OHLC prices
valid_prices = (
    (df["High"] >= df[["Open", "Close", "Low"]].max(axis=1)) &
    (df["Low"] <= df[["Open", "Close"]].min(axis=1)) &
    (df[price_columns] > 0).all(axis=1)
)

df = df[valid_prices]

# Validate volume
df = df[df["Volume"] >= 0]

# Reset index
df = df.reset_index(drop=True)

# Create output directory
os.makedirs("data/processed", exist_ok=True)

# Save cleaned data
df.to_csv(output_file, index=False)

print("\nPREPROCESSING COMPLETED")
print("Final records:", len(df))
print("Final columns:", len(df.columns))
print("Missing values:", df.isnull().sum().sum())
print("Duplicate dates:", df["Date"].duplicated().sum())
print("Saved file:", output_file)

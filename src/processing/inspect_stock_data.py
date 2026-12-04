
import pandas as pd

# Read raw stock data
file_path = "data/raw/reliance_daily.csv"
df = pd.read_csv(file_path)

print("\n========== STOCK DATA INSPECTION ==========")

# First five records
print("\nFIRST 5 RECORDS")
print(df.head())

# Dataset shape
print("\nDATASET SHAPE")
print(f"Rows: {df.shape[0]}")
print(f"Columns: {df.shape[1]}")

# Column names and data types
print("\nCOLUMN INFORMATION")
print(df.dtypes)

# Missing values
print("\nMISSING VALUES")
print(df.isnull().sum())

# Missing value percentage
print("\nMISSING VALUE PERCENTAGE")
print((df.isnull().mean() * 100).round(2))

# Duplicate records
print("\nDUPLICATE RECORDS")
print(df.duplicated().sum())

# Date range
if "Date" in df.columns:
    df["Date"] = pd.to_datetime(df["Date"], errors="coerce")
    print("\nDATE RANGE")
    print(f"Start Date: {df['Date'].min()}")
    print(f"End Date: {df['Date'].max()}")

# Statistical summary
print("\nSTATISTICAL SUMMARY")
print(df.describe())

print("\n========== INSPECTION COMPLETED ==========")

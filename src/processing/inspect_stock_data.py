import pandas as pd

# Read raw stock data
file_path = "data/raw/reliance_daily.csv"

df = pd.read_csv(file_path)

# Display first five records
print("\nFIRST 5 RECORDS")
print(df.head())

# Display dataset information
print("\nDATASET INFORMATION")
print(df.info())

# Display missing values
print("\nMISSING VALUES")
print(df.isnull().sum())

# Display total rows and columns
print("\nDATASET SHAPE")
print(df.shape)
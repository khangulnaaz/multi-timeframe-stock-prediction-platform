
import pandas as pd
import os

# Load model-ready dataset
input_file = "data/processed/reliance_daily_model_ready.csv"

df = pd.read_csv(input_file)

# Sort data chronologically
df["Date"] = pd.to_datetime(df["Date"])
df = df.sort_values("Date").reset_index(drop=True)

# Calculate 80/20 split
split_index = int(len(df) * 0.80)

train_df = df.iloc[:split_index].copy()
test_df = df.iloc[split_index:].copy()

# Create output directory
output_dir = "data/processed"
os.makedirs(output_dir, exist_ok=True)

# Save datasets
train_df.to_csv(
    f"{output_dir}/daily_train.csv",
    index=False
)

test_df.to_csv(
    f"{output_dir}/daily_test.csv",
    index=False
)

# Display results
print("CHRONOLOGICAL DATA SPLIT COMPLETED")

print("\nTRAINING DATA")
print("Records:", len(train_df))
print("Start:", train_df["Date"].min())
print("End:", train_df["Date"].max())

print("\nTESTING DATA")
print("Records:", len(test_df))
print("Start:", test_df["Date"].min())
print("End:", test_df["Date"].max())

print("\nSaved files:")
print("daily_train.csv")
print("daily_test.csv")

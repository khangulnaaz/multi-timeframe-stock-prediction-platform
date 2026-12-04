
import pandas as pd
import matplotlib.pyplot as plt

# Load prediction results
df = pd.read_csv("data/processed/daily_predictions.csv")

# Convert date
df["Date"] = pd.to_datetime(df["Date"])

# Plot
plt.figure(figsize=(14, 7))

plt.plot(
    df["Date"],
    df["Actual_Close"],
    label="Actual Close",
    linewidth=2
)

plt.plot(
    df["Date"],
    df["Predicted_Close"],
    label="Random Forest Prediction",
    linestyle="--"
)

plt.plot(
    df["Date"],
    df["Baseline_Prediction"],
    label="Baseline Prediction",
    linestyle=":"
)

plt.title("RELIANCE - Actual vs Predicted Closing Price")
plt.xlabel("Date")
plt.ylabel("Stock Price (INR)")
plt.legend()
plt.grid(True)
plt.tight_layout()

plt.savefig(
    "data/processed/daily_prediction_comparison.png",
    dpi=300
)

plt.show()

print("Prediction comparison graph saved successfully!")

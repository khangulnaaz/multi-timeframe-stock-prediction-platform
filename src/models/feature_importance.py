
import pandas as pd
import joblib

# Load trained model
model = joblib.load("models/random_forest_daily.joblib")

# Feature names
features = [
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

# Extract feature importance
importance_df = pd.DataFrame({
    "Feature": features,
    "Importance": model.feature_importances_
})

# Sort by importance
importance_df = importance_df.sort_values(
    by="Importance",
    ascending=False
)

print("\n========== FEATURE IMPORTANCE ==========")
print(importance_df.to_string(index=False))

# Save results
importance_df.to_csv(
    "data/processed/daily_feature_importance.csv",
    index=False
)

print("\nFeature importance saved successfully!")

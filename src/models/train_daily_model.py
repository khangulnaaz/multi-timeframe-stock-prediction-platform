
import pandas as pd
import numpy as np
import os
import joblib

from sklearn.ensemble import RandomForestRegressor
from sklearn.metrics import (
    mean_absolute_error,
    mean_squared_error,
    r2_score,
    mean_absolute_percentage_error
)

# File paths
train_file = "data/processed/daily_train.csv"
test_file = "data/processed/daily_test.csv"

# Load datasets
train_df = pd.read_csv(train_file)
test_df = pd.read_csv(test_file)

# Select input features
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

target = "Target_Next_Day_Close"

# Prepare training data
X_train = train_df[features]
y_train = train_df[target]

# Prepare testing data
X_test = test_df[features]
y_test = test_df[target]

# Initialize Random Forest model
model = RandomForestRegressor(
    n_estimators=300,
    max_depth=10,
    min_samples_leaf=2,
    random_state=42,
    n_jobs=-1
)

# Train model
print("Training Random Forest model...")
model.fit(X_train, y_train)

# Generate predictions
predictions = model.predict(X_test)

# Baseline: tomorrow's close = today's close
baseline_predictions = test_df["Close"].values

# Calculate model metrics
mae = mean_absolute_error(y_test, predictions)
rmse = np.sqrt(mean_squared_error(y_test, predictions))
r2 = r2_score(y_test, predictions)
mape = mean_absolute_percentage_error(y_test, predictions) * 100

# Calculate baseline metrics
baseline_mae = mean_absolute_error(y_test, baseline_predictions)
baseline_rmse = np.sqrt(
    mean_squared_error(y_test, baseline_predictions)
)

# Display results
print("\n========== RANDOM FOREST RESULTS ==========")
print(f"MAE:  {mae:.4f}")
print(f"RMSE: {rmse:.4f}")
print(f"R2 Score: {r2:.4f}")
print(f"MAPE: {mape:.2f}%")

print("\n========== BASELINE RESULTS ==========")
print(f"Baseline MAE:  {baseline_mae:.4f}")
print(f"Baseline RMSE: {baseline_rmse:.4f}")

# Save trained model
os.makedirs("models", exist_ok=True)

model_path = "models/random_forest_daily.joblib"
joblib.dump(model, model_path)

print("\nModel saved successfully!")
print("Model path:", model_path)

# Compare actual and predicted prices
results = pd.DataFrame({
    "Date": test_df["Target_Date"],
    "Actual_Close": y_test,
    "Predicted_Close": predictions,
    "Baseline_Prediction": baseline_predictions
})

results.to_csv(
    "data/processed/daily_predictions.csv",
    index=False
)

print("\nFirst 10 predictions:")
print(results.head(10).to_string(index=False))

print("\nPredictions saved to data/processed/daily_predictions.csv")

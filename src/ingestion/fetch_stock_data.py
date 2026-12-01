import yfinance as yf
import os

# NSE stock symbol
symbol = "RELIANCE.NS"

# Download historical data
stock = yf.Ticker(symbol)
data = stock.history(period="1mo", interval="1d")

# Check whether data exists
if data.empty:
    print("No stock data downloaded!")
else:
    # Create output directory
    os.makedirs("data/raw", exist_ok=True)

    # Save CSV file
    file_path = "data/raw/reliance_daily.csv"
    data.to_csv(file_path)

    print("Stock data downloaded successfully!")
    print("Total records:", len(data))
    print("Saved file:", file_path)
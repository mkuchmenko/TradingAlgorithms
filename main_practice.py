import yfinance as yf
import pandas as pd
from matplotlib import pyplot as plt

ticker="AAPL"
data=yf.download(ticker, start="2023-01-01", end="2025-01-01")

data_close=data[["Close"]].copy()

data_close.dropna(inplace=True)

data_close["SMA_20"]=data_close["Close"].rolling(window=20).mean()
data_close["SMA_50"]=data_close["Close"].rolling(window=50).mean()

data_close["Signal"]= 0
data_close.loc[data_close["SMA_20"]>data_close["SMA_50"], "Signal"]=1

data_close["Action"]=data_close["Signal"].diff()

plt.figure(figsize = (12,6))
plt.plot(data_close["Close"], label = "Close Price", alpha = 0.5, color = "blue")
plt.plot(data_close["SMA_20"], label = "SMA_20", color = "red")
plt.plot(data_close["SMA_50"], label = "SMA_50", color = "pink")
plt.title("Stock Price vs Time")

plt.legend()
plt.show()


print(data_close)
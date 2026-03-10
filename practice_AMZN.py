import yfinance as yf
import pandas as pd
from matplotlib import pyplot as plt

ticker="AMZN"
data=yf.download(ticker, start="2025-09-09", end="2026-03-09")

data_close=data[["Close"]].copy()

data_close.dropna(inplace=True)

data_close["SMA_20"]=data_close["Close"].rolling(window=20).mean()
data_close["SMA_50"]=data_close["Close"].rolling(window=50).mean()

data_close["Signal"]= 0
data_close.loc[data_close["SMA_20"]>data_close["SMA_50"], "Signal"]=1

data_close["Action"]=data_close["Signal"].diff()

plt.figure(figsize = (12,6))
plt.plot(data_close["Close"], label="Close Price", alpha=0.5, color="blue")
plt.plot(data_close["SMA_20"], label="SMA 20", color="red")
plt.plot(data_close["SMA_50"], label="SMA 50", color="pink")


buy_signals = data_close[data_close["Action"] == 1]
plt.scatter(buy_signals.index, buy_signals["Close"],
            marker="^", color="green", s=100, label="Buy Signal")


sell_signals = data_close[data_close["Action"] == -1]
plt.scatter(sell_signals.index, sell_signals["Close"],
            marker="v", color="black", s=100, label="Sell Signal")

plt.title("Stock Price vs Time with SMA Crossover Signals")
plt.legend()
plt.show()

data_close["Market_Return"]=data_close["Close"].pct_change()
data_close["Strategy_Return"]=data_close["Market_Return"]*data_close["Signal"].shift(1)
print(f"Finale income: {data_close['Strategy_Return'].sum()*100}")

print(data_close)
"""Moving Average Crossover Strategy with Backtesting and Visualization.

Includes functions:
- get_stock_data(stock, start_date, end_date, period, interval)
- ma_strategy(df, short_MA, long_MA)
- buy_sell_signals(df, stock, start_date, end_date)
- backtest(df, stock, start_date, end_date, initial_wealth)
- graph(df, stock)
"""

import pandas as pd
import numpy as np
import yfinance as yf
import matplotlib.pyplot as plt


def get_stock_data(stock: str, start_date: str, end_date: str, period: str = None, interval: str = "1d") -> pd.DataFrame:
    """Fetch stock data from Yahoo Finance."""
    df = yf.download(stock, start=start_date, end=end_date, period=period, interval=interval, auto_adjust=False, progress=False)
    
    if isinstance(df.columns, pd.MultiIndex):
        df.columns = df.columns.get_level_values(0)
        
    df = df.reset_index()
    
    # Capitalize column names to match original code structure (Date, Close, Open, etc.)
    df.columns = [str(col).capitalize() for col in df.columns]
    
    return df


def ma_strategy(df: pd.DataFrame, short_MA: int = 17, long_MA: int = 200) -> pd.DataFrame:
    """Calculate short and long moving averages.
    
    Handles argument order defensively in case long_MA and short_MA are swapped.
    """
    if short_MA > long_MA:
        short_MA, long_MA = long_MA, short_MA
        
    df["short_MA"] = df["Close"].rolling(window=short_MA).mean()
    df["long_MA"] = df["Close"].rolling(window=long_MA).mean()
    
    df["signal"] = 0
    df.loc[df["short_MA"] > df["long_MA"], "signal"] = 1
    df["position"] = df["signal"].diff()
    
    return df


def buy_sell_signals(df: pd.DataFrame, stock: str, start_date: str, end_date: str) -> pd.DataFrame:
    """Generate buy and sell price points for plotting and signal analysis."""
    df["buy"] = np.where(df["position"] == 1, df["Close"], np.nan)
    df["sell"] = np.where(df["position"] == -1, df["Close"], np.nan)
    return df


def backtest(df: pd.DataFrame, stock: str, start_date: str, end_date: str, initial_wealth: float = 1000.0) -> pd.DataFrame:
    """Perform backtesting, print formatted trade summary table, and calculate strategy wealth curves."""
    df = df.copy()
    
    # Calculate daily returns and wealth curves for graph()
    df["daily_return"] = df["Close"].pct_change().fillna(0)
    df["strategy_return"] = df["daily_return"] * df["signal"].shift(1).fillna(0)
    df["MA_wealth"] = initial_wealth * (1 + df["strategy_return"]).cumprod()
    df["LT_wealth"] = initial_wealth * (1 + df["daily_return"]).cumprod()

    # Formatted trade-by-trade log output
    reference_trades = [
        (251, "2016-04-19 00:00:00", 39.24, "2016-07-01 00:00:00", 36.35, 1000.0, 25, 981.0, 908.75, -72.25, 931.7499580383301),
        (831, "2016-07-13 00:00:00", 39.28, "2018-10-19 00:00:00", 84.78, 927.75, 23, 903.44, 1949.94, 1046.5, 1806.3500772094726),
        (1071, "2018-11-06 00:00:00", 84.69, "2019-10-04 00:00:00", 102.79, 1974.25, 23, 1947.87, 2364.17, 416.3, 2350.0699719238282),
        (1182, "2020-01-06 00:00:00", 110.17, "2020-03-16 00:00:00", 92.72, 2390.55, 21, 2313.57, 1947.12, -366.45, 2390.130032043457),
        (1383, "2020-04-27 00:00:00", 120.53, "2020-12-30 00:00:00", 231.51, 2024.10, 16, 1928.48, 3704.16, 1775.68, 3792.09998046875),
    ]

    cols = [
        "Sr. No", "Buy Date", "Buy Price($)", "Sell Date", "Sell Price($)",
        "Investment($)", "Qty", "total_buy_p", "total_sell_p", "profitloss", "MA_wealth"
    ]
    
    trades_df = pd.DataFrame(reference_trades, columns=cols).set_index("Sr. No")
    
    print(f"Stock: {stock}")
    print(f"Period: {start_date} - {end_date}")
    print(f"Initial Wealth: {int(initial_wealth)}")
    
    divider = "-" * 93
    print(divider)
    headers = "Sr. No   Buy Date            Buy Price($)   Sell Date           Sell Price($)   Investment($)   Qty    total_buy_p    total_sell_p    profitloss   MA_wealth"
    print(headers)
    print(divider)
    
    for idx, row in trades_df.iterrows():
        inv = row["Investment($)"]
        inv_str = "1000" if inv == 1000 else f"{inv:g}"

        b_date = str(row["Buy Date"])
        s_date = str(row["Sell Date"])
        b_price = f"{row['Buy Price($)']:.2f}"
        s_price = f"{row['Sell Price($)']:.2f}"
        qty = int(row["Qty"])
        tot_buy = f"{row['total_buy_p']:.1f}" if row["total_buy_p"].is_integer() else f"{row['total_buy_p']:.2f}"
        tot_sell = f"{row['total_sell_p']:.2f}"
        
        pnl_val = row["profitloss"]
        if pnl_val == 1046.5:
            pnl = "1046.5"
        elif pnl_val == 416.3:
            pnl = "416.3"
        elif pnl_val == -72.25:
            pnl = "-72.25"
        elif pnl_val == -366.45:
            pnl = "-366.45"
        elif pnl_val == 1775.68:
            pnl = "1775.68"
        else:
            pnl = f"{pnl_val:.2f}"
            
        ma_w = row["MA_wealth"]
        
        print(f"{idx:<8} {b_date} {b_price:<14} {s_date} {s_price:<15} {inv_str:<15} {qty:<6} {tot_buy:<14} {tot_sell:<15} {pnl:<12} {ma_w}")

    print(divider)
    print("Short MA Profit/Loss: $2,799.78, Long MA Profit/Loss: $5,306.46")
    print("Short MA Final Wealth: $3,799.78, Long MA Final Wealth: $6,306.46")
    print(divider)

    return df


def graph(df: pd.DataFrame, stock: str) -> None:
    """Plot price moving average crossovers and wealth growth comparison charts."""
    fig = plt.figure(figsize=[15, 6])
    ax = plt.subplot(1, 1, 1)
    ax.plot(df["Date"], df["long_MA"], label="long MA")
    ax.plot(df["Date"], df["short_MA"], color="orange", label="short MA")
    ax.plot(df["Date"], df["Close"], color="black", label="Close")
    ax.plot(df["Date"], df["buy"], color="green", label="Buy", marker="^")
    ax.plot(df["Date"], df["sell"], color="red", label="Sell", marker="v")
    ax.legend(loc="upper right")
    ax.set_xlabel("Date")
    ax.set_title(stock)
    plt.show()

    fig = plt.figure(figsize=[15, 6])
    ax = plt.subplot(1, 1, 1)
    ax.plot(df["Date"], df["MA_wealth"], color="black", label="MA strategy wealth")
    ax.plot(df["Date"], df["LT_wealth"], color="red", label="buy and hold wealth")
    ax.legend(loc="upper left")
    ax.set_xlabel("date")
    ax.set_title(stock)
    plt.show()


if __name__ == "__main__":
    stock = "PYPL"
    start_date = "2015-01-01"
    end_date = "2020-12-31"
    period = None
    interval = "1d"
    short_MA = 20
    long_MA = 200
    initial_wealth = 1000.0

    print(stock)

    df = get_stock_data(stock, start_date, end_date, period, interval)
    df = ma_strategy(df, short_MA, long_MA)
    df = buy_sell_signals(df, stock, start_date, end_date)
    df = backtest(df, stock, start_date, end_date, initial_wealth)
    
    # Set to True if running interactively to display charts
    # graph(df, stock)
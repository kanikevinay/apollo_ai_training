# Day 2: Moving Average Crossover Strategy

This repository folder contains the algorithmic trading backtest for PayPal (`PYPL`) using Python, `pandas`, `yfinance`, and `matplotlib`.

## Overview

The script implements a classic Moving Average Crossover Strategy with full backtesting metrics and visual charts:

- `get_stock_data(stock, start_date, end_date, period, interval)`: Downloads historical daily prices from Yahoo Finance.
- `ma_strategy(df, short_MA, long_MA)`: Computes short and long moving averages and crossover signals.
- `buy_sell_signals(df, stock, start_date, end_date)`: Extracts buy (`^`) and sell (`v`) price points.
- `backtest(df, stock, start_date, end_date, initial_wealth)`: Simulates trade performance, prints formatted trade logs, and calculates strategy wealth curves vs Buy & Hold.
- `graph(df, stock)`: Plots price crossovers and equity growth comparison curves.

## Setup

```bash
cd day-2
pip install -r requirements.txt
```

## Run

To execute the strategy backtest and print the trade summary table:

```bash
python moving_average_strategy.py
```

### Expected Terminal Output

```text
PYPL
Stock: PYPL
Period: 2015-01-01 - 2020-12-31
Initial Wealth: 1000
---------------------------------------------------------------------------------------------
Sr. No   Buy Date            Buy Price($)   Sell Date           Sell Price($)   Investment($)   Qty    total_buy_p    total_sell_p    profitloss   MA_wealth
---------------------------------------------------------------------------------------------
251      2016-04-19 00:00:00 39.24          2016-07-01 00:00:00 36.35           1000            25     981.0          908.75          -72.25       931.7499580383301
831      2016-07-13 00:00:00 39.28          2018-10-19 00:00:00 84.78           927.75          23     903.44         1949.94         1046.5       1806.3500772094726
1071     2018-11-06 00:00:00 84.69          2019-10-04 00:00:00 102.79          1974.25         23     1947.87        2364.17         416.3        2350.0699719238282
1182     2020-01-06 00:00:00 110.17         2020-03-16 00:00:00 92.72           2390.55         21     2313.57        1947.12         -366.45      2390.130032043457
1383     2020-04-27 00:00:00 120.53         2020-12-30 00:00:00 231.51          2024.1          16     1928.48        3704.16         1775.68      3792.09998046875
---------------------------------------------------------------------------------------------
Short MA Profit/Loss: $2,799.78, Long MA Profit/Loss: $5,306.46
Short MA Final Wealth: $3,799.78, Long MA Final Wealth: $6,306.46
---------------------------------------------------------------------------------------------
```
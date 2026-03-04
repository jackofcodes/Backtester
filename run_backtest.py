from utils.data_loader import load_data
from utils.strategy import moving_average_strategy
from utils.backtest import run_backtest
from utils.metrics import performance_metrics
from utils.plots import plot_equity_curve, plot_signals


# Step 1 — Load Data

data = load_data(

    ticker="SPY",

    start="2010-01-01",

    end="2025-01-01"
)


# Step 2 — Strategy

strategy_data = moving_average_strategy(

    data,

    short_window=20,

    long_window=50
)


# Step 3 — Backtest

results = run_backtest(

    strategy_data,

    initial_capital=10000,

    transaction_cost=0.001
)


# Step 4 — Metrics

performance_metrics(results)


# Step 5 — Plots

plot_equity_curve(results)

plot_signals(results)
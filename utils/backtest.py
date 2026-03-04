import pandas as pd

def run_backtest(df, initial_capital=10000, transaction_cost=0.001):

    data = df.copy()

    data['returns'] = data['price'].pct_change()

    data['strategy_returns'] = (
        data['returns'] * data['position']
    )

    # Transaction cost calculation
    trades = data['position'].diff().abs()

    cost = trades * transaction_cost

    data['strategy_returns'] = (
        data['strategy_returns'] - cost
    )

    # Equity curve

    data['equity_curve'] = (
        (1 + data['strategy_returns']).cumprod()
        * initial_capital
    )

    data['market_curve'] = (
        (1 + data['returns']).cumprod()
        * initial_capital
    )

    return data
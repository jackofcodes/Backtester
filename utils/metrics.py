import numpy as np

def performance_metrics(data):

    returns = data['strategy_returns'].dropna()

    equity = data['equity_curve'].dropna()

    market = data['market_curve'].dropna()


    # -----------------------
    # Core Metrics
    # -----------------------

    total_return = equity.iloc[-1] / equity.iloc[0] - 1

    market_return = market.iloc[-1] / market.iloc[0] - 1


    sharpe = (
        np.sqrt(252) *
        returns.mean() /
        returns.std()
    )


    drawdown = (
        equity /
        equity.cummax() - 1
    )

    max_drawdown = drawdown.min()


    print("\n===== PERFORMANCE METRICS =====\n")

    print("Strategy Return:", round(total_return*100,2),"%")
    print("Market Return:", round(market_return*100,2),"%")

    print("Sharpe Ratio:", round(sharpe,2))

    print("Max Drawdown:", round(max_drawdown*100,2),"%")



    # -----------------------
    # Quant Interpretation
    # -----------------------

    print("\n===== QUANT INTERPRETATION =====\n")


    # Return Comparison

    if total_return > market_return:

        print("Strategy outperformed Buy & Hold.")

    else:

        print("Strategy underperformed Buy & Hold.")



    # Sharpe Interpretation

    if sharpe < 0.5:

        print("Risk-adjusted returns are weak.")

    elif sharpe < 1:

        print("Risk-adjusted returns are moderate.")

    elif sharpe < 2:

        print("Risk-adjusted returns are strong.")

    else:

        print("Risk-adjusted returns are exceptional.")



    # Drawdown Interpretation

    if max_drawdown < -0.4:

        print("Strategy experienced very large losses.")

    elif max_drawdown < -0.25:

        print("Strategy experienced significant drawdowns.")

    else:

        print("Strategy drawdowns are controlled.")



    # Strategy Type Insight

    print("\nStrategy Behavior:")

    print("- Moving average strategies perform best in trending markets")

    print("- They struggle in sideways markets")

    print("- They provide partial crash protection")
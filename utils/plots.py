import matplotlib.pyplot as plt

def plot_equity_curve(data):

    plt.figure(figsize=(10,5))

    plt.plot(
        data['equity_curve'],
        label="Strategy"
    )

    plt.plot(
        data['market_curve'],
        label="Buy & Hold"
    )

    plt.legend()

    plt.title("Strategy vs Market")

    plt.show()


def plot_signals(data):

    plt.figure(figsize=(10,5))

    plt.plot(data['price'], label="Price")

    plt.plot(data['MA_short'], label="MA Short")

    plt.plot(data['MA_long'], label="MA Long")

    plt.legend()

    plt.title("Moving Average Strategy")

    plt.show()
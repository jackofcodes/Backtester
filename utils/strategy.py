import pandas as pd

def moving_average_strategy(data, short_window=20, long_window=50):

    df = data.copy()

    df['MA_short'] = df['price'].rolling(short_window).mean()
    df['MA_long'] = df['price'].rolling(long_window).mean()

    df['signal'] = 0

    df.loc[df['MA_short'] > df['MA_long'], 'signal'] = 1

    df['position'] = df['signal'].shift(1)

    return df
import yfinance as yf
import pandas as pd

def load_data(ticker, start, end):

    data = yf.download(
        ticker,
        start=start,
        end=end
    )

    data = data[['Close']]

    data.rename(columns={"Close": "price"}, inplace=True)

    return data
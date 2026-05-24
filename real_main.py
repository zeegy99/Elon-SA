import yfinance as yf
import pandas as pd
import matplotlib.pyplot as plt
import pandas_market_calendars as mcal
import all_stock_dates
from datetime import datetime

from functools import cmp_to_key

period = 6
tesla = yf.Ticker('TSLA')
historical_data = tesla.history(period=f'{period}y')


sentiment_data = pd.read_csv('elon_musk_quotes_with_sentiment.csv')
sentiment_data['date'] = pd.to_datetime(sentiment_data['date'])
sentiment_data['date'] = sentiment_data['date'].dt.floor('d')

start_date = pd.to_datetime(historical_data.index.min().date())
end_date = pd.to_datetime(historical_data.index.max().date())

sentiment_data = sentiment_data.sort_values(by = ['date'])

print(sentiment_data)

#how much stonk jumps on this date


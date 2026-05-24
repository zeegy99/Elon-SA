import yfinance as yf
import pandas as pd
import matplotlib.pyplot as plt
import pandas_market_calendars as mcal

def make_stock_dates(start, end):
    nyse = mcal.get_calendar('NYSE')
    return nyse.valid_days(start, end)
    



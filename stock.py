import yfinance as yf
import pandas as pd
import matplotlib.pyplot as plt
import pandas_market_calendars as mcal
import all_stock_dates



# Fetch Tesla stock data for the past 6 years
period = 6
tesla = yf.Ticker('TSLA')
historical_data = tesla.history(period=f'{period}y') #datetimeindex: [dtype = 'datetime64[ns, American/New_York]', name='Date', length = 1509, freq=None]


# Load sentiment data from CSV and convert dates
sentiment_data = pd.read_csv('elon_musk_quotes_with_sentiment.csv')
sentiment_data['date'] = pd.to_datetime(sentiment_data['date'])
sentiment_data['date'] = sentiment_data['date'].dt.floor('d')


# Define start and end dates for filtering sentiment data
start_date = pd.to_datetime(historical_data.index.min().date())
end_date = pd.to_datetime(historical_data.index.max().date())

#nyse dates
print(all_stock_dates.make_stock_dates(start_date, end_date))

# Filter sentiment data to include only dates within the stock data range
filtered_sentiment_data = sentiment_data[(sentiment_data['date'] >= start_date) & (sentiment_data['date'] <= end_date)] #index: [dtype = 'datetime64[ns]', name = 'date', freq=None]

historical_data_resampled = historical_data['Close'].resample('D').mean().interpolate(method='linear')

# Find dates in historical_data that are not in filtered_sentiment_data
all_dates = pd.date_range(start=start_date, end=end_date, freq='D')
missing_dates = all_dates[~all_dates.isin(filtered_sentiment_data['date'])]
#############               testing     #######     
print('filtered_sentiment_data')
print(filtered_sentiment_data)
count = 0
print("historical data")
for date_12 in historical_data.index:
    if date_12 not in filtered_sentiment_data:
        count += 1
print('count')
print(count)
########## CHECKS ############
#print("All dates")
#print(all_dates)
#print("MISSING DATES")
#print(missing_dates)


################################                END OF SETUP                #########################################
plt.figure(figsize=(14, 7))
plt.plot(historical_data.index, historical_data['Close'], label='Closing Price')


######################                        CHECKS                     ###################################################
print("filtered_sentiment_data index")
filtered_sentiment_data.set_index('date', inplace=True) #this is the dataset I want
print(filtered_sentiment_data.index)
#print(len(filtered_sentiment_data)) #gives 99 so is correct
print("historical_data") 
print(historical_data.index)
print(len(historical_data.index))



########################                    PLOTTING                            ##############################
# Scatter plot for tweet dates
plt.scatter(filtered_sentiment_data.index, historical_data['Close'], color='red', marker='o', label='Elon Musk Tweets')
print("we made it")

# Adding annotations for each tweet date
for i, tweet_date in filtered_sentiment_data.iterrows():
    plt.annotate('Tweet',
                 (tweet_date['date'], historical_data.loc[tweet_date['date']]['Close']),
                 textcoords="offset points",
                 xytext=(0,10),
                 ha='center',
                 fontsize=8,
                 color='red',
                 arrowprops=dict(arrowstyle='->', lw=0.5, color='gray'))

# Plot details
plt.title(f'Tesla Stock Price and Elon Musk Tweets Over the Past {period} Years')
plt.xlabel('Date')
plt.ylabel('Closing Price (USD)')
plt.legend()
plt.grid(True)
plt.tight_layout()
plt.show()



import yfinance as yf
import pandas as pd
import matplotlib.pyplot as plt
import pandas_market_calendars as mcal
import all_stock_dates
from datetime import datetime

from functools import cmp_to_key

def comparator(obj1, obj2):
    return obj1['date'].timestamp() - obj2['date'].timestamp()



period = 6
tesla = yf.Ticker('TSLA')
historical_data = tesla.history(period=f'{period}y')

print(historical_data['High'].iloc[61])
sentiment_data = pd.read_csv('elon_musk_quotes_with_sentiment.csv')
sentiment_data['date'] = pd.to_datetime(sentiment_data['date'])
sentiment_data['date'] = sentiment_data['date'].dt.floor('d')

start_date = pd.to_datetime(historical_data.index.min().date())
end_date = pd.to_datetime(historical_data.index.max().date())

#print(sentiment_data['date'])

plt.figure(figsize=(14, 7))

#sentiment_data = sorted(sentiment_data, key=cmp_to_key(comparator))

sentiment_data = sentiment_data.sort_values(by = ['date'])

#print(len(sentiment_data))
#print(len(sentiment_data['date']))

#print(len(historical_data))

i = 0
j = 0
markers = []
positive_markers = []
neutral_markers = []
negative_markers = []

stock_change_percent = []
sd = []
hd = []


hashmap = {}
while i < len(sentiment_data) and j < len(historical_data.index):
    s_d = sentiment_data['date'].iloc[i].strftime("%Y, %m, %d")
    h_d = historical_data.index[j].strftime("%Y, %m, %d")
    s_d_p_s = sentiment_data['predicted_sentiment'].iloc[i]

    sd.append(s_d)
    hd.append(h_d)

    #print(s_d)
   # print(h_d)
    if s_d < h_d:
        markers.append(i)
        High = historical_data['Open'].iloc[i]
        Low = historical_data['Close'].iloc[i]
        Spread = (High - Low) / Low 
        stock_change_percent.append(Spread)

        i += 1
    elif s_d == h_d:
        if s_d_p_s == 'positive':
            hashmap[j] = 'g'
            positive_markers.append(j)
        elif s_d_p_s == 'neutral':
            hashmap[j] = 'b'
            neutral_markers.append(j)
        else:
            hashmap[j] = 'r'
            negative_markers.append(j)
 
        markers.append(j)
        i += 1
        j += 1
        #sort by color index

        High = historical_data['Open'].iloc[j]
        Low = historical_data['Close'].iloc[j]
        Spread = (High - Low) / Low 
        stock_change_percent.append(Spread)
        
    else:
        j += 1
 
print(stock_change_percent)
print(len(stock_change_percent))
print(sentiment_data)
#print(markers)
#color-coding based on sentiment




plt.plot(historical_data.index, historical_data['Close'], markevery= markers, ms = 15, marker = 'x', mec = 'r', label='Closing Price')
#plt.scatter(historical_data.index, historical_data['Close']) ON HOLD

plt.title(f'Tesla Stock Price and Elon Musk Tweets Over the Past {period} Years')
plt.xlabel('Date')
plt.ylabel('Closing Price (USD)')
plt.legend()
plt.grid(True)
plt.tight_layout()
plt.show()


'''
import requests
import json
import csv

username = "elonmusk"
url = f"https://syndication.twitter.com/srv/timeline-profile/screen-name/{username}"

r = requests.get(url)

html = r.text

start_str = '<script id="__NEXT_DATA__" type="application/json">'
end_str = '</script></body></html>'

start_index = html.index(start_str) + len(start_str)
end_index = html.index(end_str, start_index)

json_str = html[start_index: end_index]
data = json.loads(json_str)

#print(data["props"]["pageProps"]["timeline"]["entries"][2]["content"]["tweet"]["full_text"])
words = []
words2 = []
for i in range(1):
    words.append(data["props"]["pageProps"]["timeline"]["entries"][i]["content"]["tweet"]["full_text"])


print(words)
for i in range(len(words)):
    l = 0
    r = 0
    for j in range(len(words[i])):
        r = j
        if words[i][j] == ' ':
            words2.append(words[i][l:r])
            l = r + 1
    words2.append(words[i][l:r])
    
print(words2)

file_name = "elon_musk_quotes.csv"

with open(file_name, "w", newline='') as file:
    writer = csv.DictWriter(file, fieldnames=["quote", "date", "context", "source"])
    writer.writeheader()
    for quote in words2:
        print(quote)
        writer.writerow(quote)

print(f"CSV file '{file_name}' created successfully.")
'''

import requests
import json
import csv
from datetime import datetime 

username = "elonmusk"
url = f"https://syndication.twitter.com/srv/timeline-profile/screen-name/{username}"
num_tweets = 75

r = requests.get(url)
html = r.text

start_str = '<script id="__NEXT_DATA__" type="application/json">'
end_str = '</script></body></html>'

start_index = html.index(start_str) + len(start_str)
end_index = html.index(end_str, start_index)

json_str = html[start_index: end_index]
data = json.loads(json_str)

# Extracting quotes
quotes = []
dates = []
for i in range(num_tweets):  # Adjust the range as needed to extract multiple quotes
    tweet_data = data["props"]["pageProps"]["timeline"]["entries"][i]["content"]["tweet"]
    full_text = tweet_data["full_text"]
    created_at = tweet_data["created_at"]

    tweet_date = datetime.strptime(created_at, "%a %b %d %H:%M:%S %z %Y")
    
    quotes.append(full_text)
    dates.append(tweet_date.strftime("%Y-%m-%d %H:%M:%S"))  # Format date as needed

# Writing to CSV
file_name = "elon_musk_quotes_2.csv"
with open(file_name, "w", newline='', encoding='utf-8') as file:
    writer = csv.DictWriter(file, fieldnames=["quote", "date", "context", "source"])
    writer.writeheader()
    
    for quote, date in zip(quotes, dates):
        writer.writerow({"quote": quote, "date": date, "context": "Yamato's Mom", "source": "Twitter"})
#print(dates)
print(f"CSV file '{file_name}' created successfully.")  
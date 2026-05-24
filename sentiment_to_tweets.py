import pandas as pd
from nltk.sentiment.vader import SentimentIntensityAnalyzer
from nltk.tokenize import word_tokenize
import nltk
nltk.download('punkt')
nltk.download('vader_lexicon')

# Load the CSV file
elon_quotes = pd.read_csv('elon_musk_quotes.csv')
#tweets_sa = pd.read_csv('TWEETS_SA.csv')

#print("First 5 rows of the DataFrame:")
#print(elon_quotes.head())

elon_tweets = elon_quotes['quote']
print(elon_tweets.head())

#content = tweets_sa['text']
#print(content.head())

sid = SentimentIntensityAnalyzer()

def get_sentiment_label(compound):
    if compound >= 0.05:
        return 'positive'
    elif compound <= -0.05:
        return 'negative'
    else:
        return 'neutral'
    
elon_quotes['sentiment'] = elon_quotes['quote'].apply(lambda x: sid.polarity_scores(x)['compound'])
elon_quotes['predicted_sentiment'] = elon_quotes['sentiment'].apply(get_sentiment_label)

print(elon_quotes[['quote', 'predicted_sentiment', 'date']])

elon_quotes.to_csv('elon_musk_quotes_with_sentiment.csv', index=False)


'''
# Initialize the sentiment analyzer
sid = SentimentIntensityAnalyzer()

# Function to determine sentiment of a text
def get_sentiment(text):
    scores = sid.polarity_scores(text)
    compound_score = scores['compound']
    if compound_score >= 0.05:
        return 'positive'
    elif compound_score <= -0.05:
        return 'negative'
    else:
        return 'neutral'

# Analyze each tweet and classify as positive, negative, or neutral
df['Sentiment'] = df['Tweet'].apply(lambda x: get_sentiment(x))

# Count the number of positive, negative, and neutral tweets
sentiment_counts = df['Sentiment'].value_counts()

# Print or use sentiment_counts as needed
print("Sentiment Analysis Results:")
print(sentiment_counts)
'''

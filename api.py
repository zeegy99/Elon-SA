'''
import csv
import datetime
import tweepy  # https://github.com/tweepy/tweepy
import os 
from twitter_scraper import Profile

consumer_key = "ahYnnvbUrbMW6BuPiBlqzpsc0"
consumer_secret = "FdbLwmaiT5AapE3l5sVT7SXsD4jhf8ItM8CeE2ypXvbdfGgXO4"
access_token = '1528560477600718849-hX37sp5sFGUvGLDmavSP3Totblrdtw'
access_token_secret = '6yYoK4uty88Tc1VKnLOvN4BUhwkdngGbrpuyXXbejvJxL'
bearer_token = "AAAAAAAAAAAAAAAAAAAAABxJuwEAAAAAzUBeIw0ImDOTL94pu0nkfbiPH5M%3DVUyAzVyo3kWo1106IDyApUfYnQiBhEW6CkQjHGi9iXHlY81USE"

auth = tweepy.OAuth1UserHandler(
    consumer_key, consumer_secret, access_token, access_token_secret
)

api = tweepy.API(auth)

print(api.verify_credentials().screen_name)

def get_tweets(username: str):
    """
    Pulls 3,200 (maximum allowed) most recent tweets for specified username and saves to tweets_<username>.csv
    """

    client = tweepy.Client(bearer_token)
    user_id = client.get_user(username=username).data.id
    responses = tweepy.Paginator(client.get_users_tweets, user_id, max_results=100, limit=100)
    tweets_list = [["link", "username" "tweet"]]
    currentime = datetime.datetime.now().strftime("%Y-%m-%d_%H-%M-%S")

    counter = 0
    for response in responses:
        counter += 1
        print(f"==> processing {counter * 100} to {(counter + 1) * 100} of {username}'s tweets")
        try:
            for tweet in response.data:  # see any individual tweet by id at: twitter.com/anyuser/status/TWEET_ID_HERE
                tweets_list.append([f"https://twitter.com/anyuser/status/{tweet.id}", username, tweet.text])
        except Exception as e:
            print(e)

    with open(f"tweets_{username}_{currentime}.csv", "w", encoding="utf-8", newline='') as f:
        writer = csv.writer(f)
        writer.writerows(tweets_list)

    print("Done!")


if __name__ == "__main__":
    os.chdir(os.path.dirname(os.path.abspath(__file__)))
    get_tweets('elonmusk')
'''
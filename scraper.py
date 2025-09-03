import importlib
import pandas as pd
import os

sntwitter = importlib.import_module("snscrape.modules.twitter")

def scrape_tweets(query="#nifty50", limit=20):
    tweets = []
    try:
        for i, tweet in enumerate(sntwitter.TwitterSearchScraper(query).get_items()):
            if i >= limit:
                break
            tweets.append({
                "date": tweet.date,
                "user": tweet.user.username,
                "content": tweet.rawContent,
                "likes": tweet.likeCount,
                "retweets": tweet.retweetCount
            })
        df = pd.DataFrame(tweets)
        # save a copy
        df.to_parquet("sample_output.parquet", index=False)
        return df
    except Exception as e:
        print("⚠️ Live scrape failed, loading saved data...", e)
        if os.path.exists("sample_output.parquet"):
            return pd.read_parquet("sample_output.parquet")
        else:
            return pd.DataFrame([{"date": "NA", "user": "demo", "content": "No tweets available", "likes": 0, "retweets": 0}])

#!/usr/bin/env python3
"""Test posting tweet ke Twitter"""

import random
import sys
sys.path.insert(0, '/root/.openclaw/workspace/twitter_bot')

try:
    import tweepy
    HAVE_TWEEPY = True
except ImportError:
    print("tweepy belum terinstall. Install: pip3 install tweepy")
    HAVE_TWEEPY = False

from config import TWITTER_CONFIG, CATEGORIES

SAMPLE_TWEETS = [
    "Minum air putih 8 gelas sehari membantu hidrasi tubuh. #HealthTips #HealthyLife",
    "AI tidak akan menggantikan manusia, tapi yang pakai AI akan menggantikan yang tidak. #AI #Technology",
    "Otak manusia punya 86 miliar neuron. #Science #Facts",
    "Kenapa programmer suka kopi? Karena Java tanpa kopi error. #Humor #Programming",
    "Tidur 7-8 jam penting untuk kesehatan. #Health #Wellness"
]

def post_tweet():
    if not HAVE_TWEEPY:
        print("Install tweepy dulu: pip3 install tweepy")
        return
    
    try:
        client = tweepy.Client(
            consumer_key=TWITTER_CONFIG['consumer_key'],
            consumer_secret=TWITTER_CONFIG['consumer_secret'],
            access_token=TWITTER_CONFIG['access_token'],
            access_token_secret=TWITTER_CONFIG['access_token_secret']
        )
        
        tweet = random.choice(SAMPLE_TWEETS)
        response = client.create_tweet(text=tweet)
        
        print(f"Tweet berhasil! ID: {response.data['id']}")
        print(f"Text: {tweet}")
        
    except Exception as e:
        print(f"Error: {e}")

if __name__ == '__main__':
    print("Test Post Tweet")
    print("API Key:", TWITTER_CONFIG['consumer_key'][:10] + "...")
    post_tweet()

import aiohttp
import feedparser
from config import *
import asyncio

# Reddit async fetch
async def fetch_reddit(session, subreddit):
    url = f"https://www.reddit.com/r/{subreddit}/new.json?limit={LIMIT}"
    headers = {'User-Agent': REDDIT_USER_AGENT}
    async with session.get(url, headers=headers) as r:
        data = await r.json()
        posts = [post['data']['title'] for post in data['data']['children']]
        filtered = [p for p in posts if any(k.lower() in p.lower() for k in KEYWORDS)]
        return filtered

async def get_reddit_posts():
    async with aiohttp.ClientSession() as session:
        tasks = [fetch_reddit(session, sub) for sub in REDDIT_SUBREDDITS]
        results = await asyncio.gather(*tasks)
        return [item for sublist in results for item in sublist]

# CoinGecko for low-market-cap coins
async def get_crypto_gems():
    async with aiohttp.ClientSession() as session:
        url = f"{COINGECKO_API_URL}?vs_currency={COINGECKO_CURRENCY}&order=market_cap_asc&per_page={LIMIT}&page=1"
        async with session.get(url) as r:
            data = await r.json()
            coins = [f"{coin['name']} (${coin['symbol'].upper()}) - ${coin['current_price']}" for coin in data]
            return coins

# Medium RSS feed
async def get_medium_projects():
    url = "https://medium.com/feed/tag/web3"
    feed = feedparser.parse(url)
    entries = [e.title for e in feed.entries[:LIMIT]]
    filtered = [e for e in entries if any(k.lower() in e.lower() for k in KEYWORDS)]
    return filtered
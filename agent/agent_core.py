import asyncio
from sources import get_reddit_posts, get_crypto_gems, get_medium_projects

# Fetch all sources asynchronously
async def fetch_opportunities():
    reddit = get_reddit_posts()
    crypto = get_crypto_gems()
    medium = get_medium_projects()
    
    results = await asyncio.gather(reddit, crypto, medium)
    combined = [item for sublist in results for item in sublist]
    return combined

# Keep track of already sent opportunities
SENT_OPPORTUNITIES = set()

async def get_new_opportunities():
    all_ops = await fetch_opportunities()
    new_ops = [op for op in all_ops if op not in SENT_OPPORTUNITIES]
    for op in new_ops:
        SENT_OPPORTUNITIES.add(op)
    return new_ops
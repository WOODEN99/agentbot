import os

# Telegram
BOT_TOKEN = os.getenv("BOT_TOKEN")

# Reddit API
REDDIT_CLIENT_ID = os.getenv("REDDIT_CLIENT_ID")
REDDIT_CLIENT_SECRET = os.getenv("REDDIT_CLIENT_SECRET")
REDDIT_USER_AGENT = os.getenv("REDDIT_USER_AGENT")

# CoinGecko
COINGECKO_API_URL = "https://api.coingecko.com/api/v3/coins/markets"
COINGECKO_CURRENCY = "usd"

# Sources
REDDIT_SUBREDDITS = ["WorkOnline", "CryptoJobs", "NFTs", "cryptocurrency"]

# Keywords to filter opportunities
KEYWORDS = ["hiring", "job", "freelance", "moderator", "ambassador", "video editor", "project", "web3", "crypto"]

# Number of results per source
LIMIT = 5

# Monitoring interval (seconds)
CHECK_INTERVAL = 300  # 5 minutes
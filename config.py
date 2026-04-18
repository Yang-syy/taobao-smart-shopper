# Taobao Smart Shopper Configuration

# Telegram Bot Token
# Get it from @BotFather on Telegram
TELEGRAM_TOKEN = "YOUR_TELEGRAM_BOT_TOKEN_HERE"

# Playwright Browser Path (for macOS)
PLAYWRIGHT_BROWSERS_PATH = "/Users/songyangyang/Library/Caches/ms-playwright/chromium_headless_shell-1208/chrome-headless-shell-mac-arm64/chrome-headless-shell"

# Search Settings
MAX_PRODUCTS = 20  # Number of products to analyze
TOP_RESULTS = 3     # Number of top results to return

# Value Score Weights
SALES_WEIGHT = 0.4
REVIEWS_WEIGHT = 0.3
# Value Score Formula: (sales * SALES_WEIGHT + reviews * REVIEWS_WEIGHT) / price

# 🛒 Taobao Smart Shopper

AI-powered Taobao shopping assistant - finds the best value products based on price, reviews, and sales volume.

## Features

- 🔍 Smart product search on Taobao
- 📊 Analyzes price, review count, and sales volume
- 🏆 Ranks products by value score
- 📱 Telegram Bot interface - search from anywhere

## Quick Start

### 1. Install Dependencies

```bash
pip install -r requirements.txt
playwright install chromium
```

### 2. Set up Telegram Bot

1. Message @BotFather on Telegram
2. Create a new bot and get your token
3. Add token to `config.py`

### 3. Run the Bot

```bash
python bot.py
```

### 4. Search Products

Send a message to your Telegram bot:
```
帮我找 iPhone 15 手机壳
```

## How It Works

1. User sends product query via Telegram
2. Bot searches Taobao using Playwright
3. Products are ranked by value score:
   - `score = (sales * 0.4 + reviews * 0.3) / price`
4. Top 3 recommendations are returned

## Project Structure

```
taobao-smart-shopper/
├── bot.py          # Telegram bot handler
├── search.py       # Taobao search logic
├── config.py       # Configuration
├── requirements.txt
└── README.md
```

## Configuration

Edit `config.py`:
```python
TELEGRAM_TOKEN = "your-telegram-bot-token"
```

## Tech Stack

- Python 3
- Playwright (browser automation)
- python-telegram-bot

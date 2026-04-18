"""
Taobao Smart Shopper - Telegram Bot
Connect to Telegram and handle user search requests
"""

import sys
import os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

from search import search_and_analyze
from telegram import TelegramBot

def main():
    """Start the Telegram bot"""
    print("🛒 Taobao Smart Shopper Bot")
    print("━━━━━━━━━━━━━━━━━━━━")
    
    bot = TelegramBot()
    
    print("✅ Bot is running!")
    print("📱 Send a message on Telegram to search products")
    print("   Example: 帮我找 iPhone 15 手机壳")
    print("━━━━━━━━━━━━━━━━━━━━")
    print("\nPress Ctrl+C to stop\n")
    
    bot.run()


if __name__ == "__main__":
    main()

"""
Telegram Bot wrapper for Taobao Smart Shopper
"""

import time
import threading
from telegram.ext import CommandHandler, MessageHandler, Filters, Updater

# Telegram Bot Token - GET FROM @BotFather on Telegram
TELEGRAM_TOKEN = "YOUR_TELEGRAM_BOT_TOKEN_HERE"


class TelegramBot:
    """Simple Telegram bot wrapper"""
    
    def __init__(self, token: str = None):
        self.token = token or TELEGRAM_TOKEN
        self.updater = Updater(token=self.token, use_context=True)
        self.dp = self.updater.dispatcher
        
        # Register handlers
        self.dp.add_handler(CommandHandler("start", self.start_handler))
        self.dp.add_handler(CommandHandler("help", self.help_handler))
        self.dp.add_handler(MessageHandler(Filters.text & ~Filters.command, self.search_handler))
        
        # Error handler
        self.dp.add_error_handler(self.error_handler)
    
    def start_handler(self, update, context):
        """Handle /start command"""
        message = (
            "🛒 *Taobao Smart Shopper*\n\n"
            "我来帮你找淘宝高性价比商品！\n\n"
            "发送你要找的商品，比如：\n"
            "`帮我找 iPhone 15 手机壳`\n\n"
            "我会自动搜索并返回性价比最高的产品链接 🔍"
        )
        context.bot.send_message(
            chat_id=update.effective_chat.id,
            text=message,
            parse_mode="Markdown"
        )
    
    def help_handler(self, update, context):
        """Handle /help command"""
        message = (
            "📖 *使用帮助*\n\n"
            "• 直接发送商品名称即可搜索\n"
            "• 支持中文描述\n"
            "• 示例：`iPhone 15 手机壳`\n"
            "• 示例：`运动鞋 男`\n\n"
            "我会分析价格、销量、评价，\n"
            "给你性价比最高的选择！💡"
        )
        context.bot.send_message(
            chat_id=update.effective_chat.id,
            text=message,
            parse_mode="Markdown"
        )
    
    def search_handler(self, update, context):
        """Handle search requests"""
        query = update.message.text.strip()
        
        if not query:
            return
        
        # Send "searching" message
        search_msg = context.bot.send_message(
            chat_id=update.effective_chat.id,
            text="🔍 搜索中，请稍候..."
        )
        
        try:
            # Perform search
            result = search_and_analyze(query)
            
            # Edit message with results
            context.bot.edit_message_text(
                chat_id=update.effective_chat.id,
                message_id=search_msg.message_id,
                text=result
            )
            
        except Exception as e:
            context.bot.edit_message_text(
                chat_id=update.effective_chat.id,
                message_id=search_msg.message_id,
                text=f"❌ 搜索出错：{str(e)}\n\n请稍后重试或换一种商品描述"
            )
    
    def error_handler(self, update, context):
        """Handle errors"""
        print(f"Error: {context.error}")
    
    def run(self):
        """Start the bot"""
        self.updater.start_polling()
        self.updater.idle()


if __name__ == "__main__":
    bot = TelegramBot()
    print("Bot token:", bot.token)
    print("Please set your TELEGRAM_TOKEN in config.py or telegram.py")

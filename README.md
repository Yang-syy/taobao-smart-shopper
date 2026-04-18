# 🛒 淘宝智能购物助手

AI-powered Taobao shopping assistant - finds the best value products based on price, reviews, and sales volume.

## 🚀 Quick Start with GitHub Codespaces

**One-click deployment:**

1. Click the **Code** button on this repository
2. Go to **Codespaces** tab
3. Click **Create codespace on main**
4. Wait for setup to complete (~2-3 minutes)
5. The web app will automatically open!

**Manual start:**
```bash
python app.py
```

Then open **http://localhost:5000** in your browser.

## 📱 Features

- 🔍 **Smart Search** - Input any product name, get AI-ranked results
- 📊 **Value Analysis** - Analyzes price, sales volume, and reviews
- 🏆 **Top 3 Recommendations** - Returns the best value products
- 🌐 **Beautiful Web Interface** - Works on desktop and mobile

## 💡 How It Works

The app uses Playwright (browser automation) to:
1. Search Taobao for your product
2. Extract product data (price, sales, reviews)
3. Calculate a **Value Score** = `(sales × 0.4 + reviews × 0.3) / price`
4. Return the top 3 best value products with direct links

## 🛠️ Local Development

```bash
# Clone the repo
git clone https://github.com/Yang-syy/taobao-smart-shopper.git
cd taobao-smart-shopper

# Install dependencies
pip install -r requirements.txt
playwright install chromium

# Run the app
python app.py
```

## 📁 Project Structure

```
taobao-smart-shopper/
├── app.py              # Flask web application
├── search.py           # Taobao search + analysis logic
├── bot.py              # Telegram bot (optional)
├── telegram.py         # Telegram bot implementation
├── config.py           # Configuration
├── requirements.txt    # Python dependencies
├── templates/
│   └── index.html      # Web interface HTML
├── static/
│   ├── style.css       # Styles
│   └── script.js       # Frontend JavaScript
└── .devcontainer/
    ├── devcontainer.json  # Codespaces config
    └── setup.sh           # Setup script
```

## ⚙️ Tech Stack

- **Backend**: Python + Flask
- **Browser Automation**: Playwright
- **Frontend**: HTML/CSS/JavaScript
- **Deployment**: GitHub Codespaces

## ⚠️ Note

This is an educational project demonstrating AI-powered product research. Please use responsibly and respect Taobao's terms of service.

## 📄 License

MIT

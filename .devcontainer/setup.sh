#!/bin/bash
# Setup script for GitHub Codespaces

echo "🛒 Installing Taobao Smart Shopper dependencies..."

# Upgrade pip
pip install --upgrade pip

# Install Python dependencies
pip install flask playwright pandas requests

# Install Playwright browsers
playwright install chromium
playwright install-deps chromium

echo "✅ Setup complete!"
echo "🌐 Run 'python app.py' to start the web app"

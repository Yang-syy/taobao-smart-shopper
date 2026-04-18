"""
Taobao Smart Shopper - Product Search Module
Uses Playwright to search Taobao and analyze product value
"""

import json
import re
import time
from playwright.sync_api import sync_playwright

EXECUTABLE_PATH = "/Users/songyangyang/Library/Caches/ms-playwright/chromium_headless_shell-1208/chrome-headless-shell-mac-arm64/chrome-headless-shell"


def search_taobao(query: str, max_products: int = 20) -> list[dict]:
    """
    Search Taobao for products and return analyzed results
    
    Args:
        query: Product search query
        max_products: Maximum number of products to analyze
        
    Returns:
        List of product dictionaries with analyzed data
    """
    products = []
    
    with sync_playwright() as p:
        browser = p.chromium.launch(
            headless=True,
            executable_path=EXECUTABLE_PATH
        )
        context = browser.new_context(
            user_agent="Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) AppleWebKit/537.36"
        )
        page = context.new_page()
        
        # Navigate to Taobao search
        search_url = f"https://s.taobao.com/search?q={query.replace(' ', '+')}"
        print(f"Searching: {search_url}")
        
        try:
            page.goto(search_url, timeout=30000, wait_until="networkidle")
            time.sleep(3)
            
            # Wait for product items to load
            page.wait_for_selector(".item", timeout=10000)
            
            # Extract product data
            items = page.query_selector_all(".item")
            
            for item in items[:max_products]:
                try:
                    # Get product link
                    link_elem = item.query_selector("a.pic-link")
                    href = link_elem.get_attribute("href") if link_elem else ""
                    if href and not href.startswith("http"):
                        href = "https:" + href
                    
                    # Get title
                    title_elem = item.query_selector("a.pic-link img")
                    title = title_elem.get_attribute("alt") if title_elem else "Unknown"
                    
                    # Get price
                    price_elem = item.query_selector(".price")
                    price_text = price_elem.inner_text() if price_elem else "0"
                    price = float(re.search(r"[\d.]+", price_text).group()) if re.search(r"[\d.]+", price_text) else 0
                    
                    # Get sales volume
                    sales_elem = item.query_selector(".deal-cnt")
                    sales_text = sales_elem.inner_text() if sales_elem else "0"
                    sales = int(re.search(r"\d+", sales_text).group()) if re.search(r"\d+", sales_text) else 0
                    
                    # Get reviews count
                    reviews_elem = item.query_selector(".comment")
                    reviews_text = reviews_elem.inner_text() if reviews_elem else "0"
                    reviews = int(re.search(r"\d+", reviews_text).group()) if re.search(r"\d+", reviews_text) else 0
                    
                    # Get shop name
                    shop_elem = item.query_selector(".shop")
                    shop = shop_elem.inner_text() if shop_elem else "Unknown"
                    
                    if title and title != "Unknown":
                        products.append({
                            "title": title[:80],
                            "price": price,
                            "sales": sales,
                            "reviews": reviews,
                            "shop": shop,
                            "url": href
                        })
                        
                except Exception as e:
                    continue
                    
        except Exception as e:
            print(f"Search error: {e}")
        finally:
            browser.close()
    
    return products


def analyze_products(products: list[dict]) -> list[dict]:
    """
    Analyze products and calculate value score
    Score = (sales * 0.4 + reviews * 0.3) / price
    """
    for p in products:
        if p["price"] > 0:
            p["value_score"] = (p["sales"] * 0.4 + p["reviews"] * 0.3) / p["price"]
        else:
            p["value_score"] = 0
    
    # Sort by value score descending
    products.sort(key=lambda x: x["value_score"], reverse=True)
    return products


def format_results(products: list[dict], query: str) -> str:
    """Format products for Telegram message"""
    if not products:
        return f"❌ 没有找到「{query}」的相关产品"
    
    top_products = products[:3]
    
    message = f"🔍 「{query}」搜索结果\n"
    message += f"━━━━━━━━━━━━━━━━━━━━\n\n"
    
    for i, p in enumerate(top_products, 1):
        message += f"{i}. 🏷️ {p['title']}\n"
        message += f"   💰 价格: ¥{p['price']:.2f}\n"
        message += f"   📦 销量: {p['sales']:,}\n"
        message += f"   ⭐ 评价: {p['reviews']:,}\n"
        message += f"   🏪 店铺: {p['shop']}\n"
        message += f"   🔗 {p['url']}\n\n"
    
    message += "━━━━━━━━━━━━━━━━━━━━\n"
    message += "💡 以上为性价比最高推荐"
    
    return message


def search_and_analyze(query: str) -> str:
    """Main search function"""
    print(f"Searching Taobao for: {query}")
    products = search_taobao(query)
    products = analyze_products(products)
    return format_results(products, query)


if __name__ == "__main__":
    # Test
    result = search_and_analyze("iPhone 15 手机壳")
    print(result)

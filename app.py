"""
Taobao Smart Shopper - Flask Web Application
Run with: python app.py
"""

from flask import Flask, render_template, request, jsonify
import search as search_module

app = Flask(__name__)


@app.route("/")
def index():
    """Serve the main web page"""
    return render_template("index.html")


@app.route("/api/search", methods=["POST"])
def search():
    """Handle product search requests"""
    data = request.get_json()
    query = data.get("query", "").strip()
    
    if not query:
        return jsonify({"error": "请输入商品名称"}), 400
    
    try:
        # Perform search using Playwright
        result_text = search_module.search_and_analyze(query)
        
        # Parse the result into structured data
        return jsonify({
            "success": True,
            "query": query,
            "result": result_text
        })
        
    except Exception as e:
        return jsonify({
            "success": False,
            "error": str(e)
        }), 500


@app.route("/health")
def health():
    """Health check endpoint"""
    return jsonify({"status": "ok"})


if __name__ == "__main__":
    print("🛒 Taobao Smart Shopper Web App")
    print("🌐 Open http://localhost:5000 in your browser")
    app.run(host="0.0.0.0", port=5000, debug=True)

/* Taobao Smart Shopper - Web Interface JavaScript */

// Handle Enter key in search input
document.getElementById('searchInput').addEventListener('keypress', function(e) {
    if (e.key === 'Enter') {
        performSearch();
    }
});

async function performSearch() {
    const query = document.getElementById('searchInput').value.trim();
    
    if (!query) {
        showError('请输入商品名称');
        return;
    }
    
    // Show loading
    hideError();
    hideResults();
    showLoading();
    
    try {
        const response = await fetch('/api/search', {
            method: 'POST',
            headers: {
                'Content-Type': 'application/json'
            },
            body: JSON.stringify({ query: query })
        });
        
        const data = await response.json();
        
        hideLoading();
        
        if (data.success) {
            displayResults(data.result, query);
        } else {
            showError(data.error || '搜索失败，请稍后重试');
        }
        
    } catch (error) {
        hideLoading();
        showError('网络错误：' + error.message);
    }
}

function displayResults(resultText, query) {
    const resultsDiv = document.getElementById('results');
    const titleEl = document.getElementById('resultsTitle');
    const contentEl = document.getElementById('resultsContent');
    
    titleEl.textContent = `「${query}」搜索结果`;
    
    // Parse the result text and create HTML
    contentEl.innerHTML = parseResultToHTML(resultText);
    
    resultsDiv.classList.remove('hidden');
}

function parseResultToHTML(text) {
    // Simple parser for the formatted result
    // Format: "🔍 「{query}」搜索结果\n---\n\n1. 🏷️ {title}\n..."
    
    const lines = text.split('\n');
    let html = '';
    let currentProduct = null;
    let productIndex = 0;
    
    for (const line of lines) {
        if (line.match(/^\d+\.\s*🏷️/)) {
            if (currentProduct) {
                html += createProductHTML(currentProduct, ++productIndex);
            }
            currentProduct = { title: line.replace(/^\d+\.\s*🏷️\s*/, '') };
        } else if (line.match(/^\s*💰/)) {
            const price = line.match(/[\d.]+/)?.[0] || '0';
            if (currentProduct) currentProduct.price = price;
        } else if (line.match(/^\s*📦/)) {
            const sales = line.match(/[\d,]+/)?.[0] || '0';
            if (currentProduct) currentProduct.sales = sales;
        } else if (line.match(/^\s*⭐/)) {
            const reviews = line.match(/[\d,]+/)?.[0] || '0';
            if (currentProduct) currentProduct.reviews = reviews;
        } else if (line.match(/^\s*🔗/)) {
            const url = line.trim();
            if (currentProduct) currentProduct.url = url;
        }
    }
    
    if (currentProduct) {
        html += createProductHTML(currentProduct, ++productIndex);
    }
    
    if (!html) {
        return `<p style="text-align:center; padding:20px; color:#666;">${text}</p>`;
    }
    
    return html;
}

function createProductHTML(product, index) {
    return `
        <div class="product-item">
            <div class="product-header">
                <div class="rank">${index}</div>
                <div class="product-title">${product.title || '未知商品'}</div>
            </div>
            <div class="product-stats">
                <div class="stat">
                    <div class="stat-label">💰 价格</div>
                    <div class="stat-value price">¥${product.price || '0'}</div>
                </div>
                <div class="stat">
                    <div class="stat-label">📦 销量</div>
                    <div class="stat-value">${product.sales || '0'}</div>
                </div>
                <div class="stat">
                    <div class="stat-label">⭐ 评价</div>
                    <div class="stat-value">${product.reviews || '0'}</div>
                </div>
            </div>
            ${product.url ? `<a href="${product.url}" target="_blank" class="product-link">🔗 在淘宝打开</a>` : ''}
        </div>
    `;
}

function showLoading() {
    document.getElementById('loading').classList.remove('hidden');
}

function hideLoading() {
    document.getElementById('loading').classList.add('hidden');
}

function showError(message) {
    const errorDiv = document.getElementById('error');
    errorDiv.textContent = message;
    errorDiv.classList.remove('hidden');
}

function hideError() {
    document.getElementById('error').classList.add('hidden');
}

function hideResults() {
    document.getElementById('results').classList.add('hidden');
}

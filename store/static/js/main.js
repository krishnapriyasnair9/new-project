// Cart State Management
let cartCount = 0;

function addToCart() {
    cartCount++;
    document.getElementById('cart-count').textContent = cartCount;
    showToast('Item added to cart!');
}

function showToast(message) {
    const toast = document.getElementById('toast');
    toast.textContent = message;
    toast.classList.add('show');
    
    setTimeout(() => {
        toast.classList.remove('show');
    }, 3000);
}

// Fetch all products for Home Page
async function fetchProducts() {
    try {
        const response = await fetch('/api/products');
        const products = await response.json();
        
        const grid = document.getElementById('product-grid');
        grid.innerHTML = '';
        
        products.forEach(product => {
            const card = document.createElement('div');
            card.className = 'product-card';
            
            card.innerHTML = `
                <div class="product-image-container">
                    <img src="${product.image}" alt="${product.name}" class="product-image">
                </div>
                <div class="product-info">
                    <h3 class="product-name">${product.name}</h3>
                    <div class="product-price">$${product.price.toFixed(2)}</div>
                    <div class="product-actions">
                        <a href="/product/${product.id}/" class="btn-outline">View Details</a>
                    </div>
                </div>
            `;
            
            grid.appendChild(card);
        });
    } catch (error) {
        console.error('Error fetching products:', error);
        document.getElementById('product-grid').innerHTML = '<div class="loading-spinner">Failed to load products. Please try again later.</div>';
    }
}

// Fetch single product for Detail Page
async function fetchProductDetail(id) {
    try {
        const response = await fetch(`/api/products/${id}`);
        if (!response.ok) {
            throw new Error('Product not found');
        }
        
        const product = await response.json();
        const container = document.getElementById('product-detail-container');
        
        container.innerHTML = `
            <div class="detail-image-wrapper">
                <img src="${product.image}" alt="${product.name}" class="detail-image">
            </div>
            <div class="detail-info">
                <h1 class="detail-title">${product.name}</h1>
                <div class="detail-price">$${product.price.toFixed(2)}</div>
                <p class="detail-description">${product.description}</p>
                <button class="btn-primary btn-block" onclick="addToCart()">Add to Cart</button>
            </div>
        `;
    } catch (error) {
        console.error('Error fetching product detail:', error);
        document.getElementById('product-detail-container').innerHTML = `
            <div class="loading-spinner" style="grid-column: 1 / -1; color: red;">
                <h2>Oops! Product not found.</h2>
                <a href="/" style="color: var(--accent-color); text-decoration: underline; margin-top: 1rem; display: inline-block;">Return to Home</a>
            </div>
        `;
    }
}

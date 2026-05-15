from django.shortcuts import render
from django.http import JsonResponse

# Mock data
PRODUCTS = [
    {
        "id": 1,
        "name": "Sony WH-1000XM5 Noise Canceling Headphones",
        "price": 398.00,
        "description": "Industry-leading noise canceling with two processors and eight microphones. Magnificent sound, engineered to perfection with the new Integrated Processor V1. Crystal clear hands-free calling.",
        "image": "https://images.unsplash.com/photo-1618366712010-f4ae9c647dcb?auto=format&fit=crop&q=80&w=800"
    },
    {
        "id": 2,
        "name": "Apple Watch Ultra 2",
        "price": 799.00,
        "description": "The most rugged and capable Apple Watch. Designed for outdoor adventures and supercharged workouts with a lightweight titanium case, extra-long battery life, and the brightest display ever.",
        "image": "https://images.unsplash.com/photo-1434493789847-2f02b0c4e20b?auto=format&fit=crop&q=80&w=800"
    },
    {
        "id": 3,
        "name": "Mechanical Gaming Keyboard RK61",
        "price": 49.99,
        "description": "Ultra-compact wireless mechanical keyboard with 60% layout. Blue switches for tactile feedback. RGB backlit with 18 backlight modes. Compatible with Windows, macOS, Android, and iOS.",
        "image": "https://images.unsplash.com/photo-1595225476474-87563907a212?auto=format&fit=crop&q=80&w=800"
    },
    {
        "id": 4,
        "name": "Logitech MX Master 3S",
        "price": 99.99,
        "description": "Advanced wireless mouse with MagSpeed scrolling. 8K DPI track-on-glass sensor. Quiet clicks and ergonomic design for all-day comfort. Connect up to 3 devices via Bluetooth or Logi Bolt.",
        "image": "https://images.unsplash.com/photo-1527864550417-7fd91fc51a46?auto=format&fit=crop&q=80&w=800"
    },
    {
        "id": 5,
        "name": "Minimalist Desk Mat",
        "price": 29.99,
        "description": "Premium PU leather desk pad. Waterproof and easy to clean. Provides a smooth surface for your mouse and keyboard. Elegant addition to any workspace.",
        "image": "https://images.unsplash.com/photo-1621252179027-94459d278660?auto=format&fit=crop&q=80&w=800"
    },
    {
        "id": 6,
        "name": "Anker 737 Power Bank",
        "price": 149.99,
        "description": "Ultra-powerful 24,000mAh portable charger with 140W two-way fast charging. Smart digital display shows output and input power. Perfect for laptops and phones.",
        "image": "https://images.unsplash.com/photo-1609091839311-d5365f9ff1c5?auto=format&fit=crop&q=80&w=800"
    }
]

# API Endpoints
def api_products(request):
    """Return all products as JSON array"""
    return JsonResponse(PRODUCTS, safe=False)

def api_product_detail(request, product_id):
    """Return a single product by ID"""
    product = next((p for p in PRODUCTS if p["id"] == product_id), None)
    if product:
        return JsonResponse(product)
    else:
        return JsonResponse({"error": "Product not found"}, status=404)

# Views for rendering templates
def index(request):
    """Render the home page"""
    return render(request, 'store/index.html')

def product_detail_page(request, product_id):
    """Render the product detail page"""
    # Just render the page, Javascript will fetch the actual data
    return render(request, 'store/product.html', {'product_id': product_id})

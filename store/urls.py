from django.urls import path
from . import views

urlpatterns = [
    # Pages
    path('', views.index, name='index'),
    path('product/<int:product_id>/', views.product_detail_page, name='product_detail_page'),
    
    # API endpoints
    path('api/products', views.api_products, name='api_products'),
    path('api/products/<int:product_id>', views.api_product_detail, name='api_product_detail'),
]

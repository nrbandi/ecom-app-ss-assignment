from django.urls import path
from .views import ProductListCreateView, ProductRetrieveUpdateView, ProductDeleteView

urlpatterns = [
    path('products', ProductListCreateView.as_view(), name='product-list-create'),
    path('products/<str:product_id>', ProductRetrieveUpdateView.as_view(), name='product-retrieve-update'),
    path('products/<str:product_id>/delete', ProductDeleteView.as_view(), name='product-delete'),
]
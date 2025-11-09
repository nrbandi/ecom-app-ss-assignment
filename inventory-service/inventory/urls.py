from django.urls import path
from .views import CreateInventoryView, ListInventoryView, GetStockView, SetStockView, AdjustStockView, DeleteInventoryView

urlpatterns = [
    path('add', CreateInventoryView.as_view(), name='create-stock'),
    path('', ListInventoryView.as_view(), name='list-inventory'),
    path('<str:product_id>', GetStockView.as_view(), name='get-stock'),
    path('<str:product_id>/set', SetStockView.as_view(), name='set-stock'),
    path('<str:product_id>/adjust', AdjustStockView.as_view(), name='adjust-stock'),
    path('<str:product_id>/delete', DeleteInventoryView.as_view(), name='delete-stock'),
]
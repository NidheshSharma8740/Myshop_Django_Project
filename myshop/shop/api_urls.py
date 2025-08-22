
from django.urls import path
from .api_views import OrderAmountAPI

urlpatterns = [
    path('order-amount/<int:pk>/', OrderAmountAPI.as_view(), name='order_amount_api'),
]

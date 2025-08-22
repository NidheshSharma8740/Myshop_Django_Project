
from django.contrib import admin
from django.urls import path, include
from shop import views

urlpatterns = [
    path('admin/', admin.site.urls),
    path('', views.product_list, name='product_list'),
    path('order/<int:product_id>/', views.create_order_item, name='create_order_item'),
    path('order-detail/<int:order_item_id>/', views.order_item_detail, name='order_item_detail'),
    path('api/', include('shop.api_urls')),
]

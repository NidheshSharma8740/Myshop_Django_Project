
from django.shortcuts import render, redirect, get_object_or_404
from .models import Product, OrderItem

def product_list(request):
    products = Product.objects.all()
    return render(request, 'shop/product_list.html', {'products': products})

def create_order_item(request, product_id):
    product = get_object_or_404(Product, id=product_id)
    if request.method == 'POST':
        try:
            quantity = int(request.POST.get('quantity', 1))
            if quantity < 1:
                quantity = 1
        except (TypeError, ValueError):
            quantity = 1
        order_item = OrderItem.objects.create(product=product, quantity=quantity)
        return redirect('order_item_detail', order_item.id)
    return render(request, 'shop/order_form.html', {'product': product})

def order_item_detail(request, order_item_id):
    order_item = get_object_or_404(OrderItem, id=order_item_id)
    amount = order_item.get_amount()
    return render(request, 'shop/order_detail.html', {'item': order_item, 'amount': amount})

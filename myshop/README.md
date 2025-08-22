
# MyShop – Django + Templates + DRF API

A minimal, ready-to-run Django project that shows:
- Product listing (template-based)
- Create an OrderItem with quantity
- Calculate amount = price * quantity
- API endpoint to fetch OrderItem with computed amount

## Quickstart

```bash
python -m venv venv
venv\Scripts\activate  # on Windows
# source venv/bin/activate  # on Mac/Linux

pip install -r requirements.txt

python manage.py makemigrations
python manage.py migrate
python manage.py createsuperuser  # add products via /admin
python manage.py runserver
```

Open:
- `http://127.0.0.1:8000/` → Products list & order flow
- `http://127.0.0.1:8000/admin/` → Add products
- `http://127.0.0.1:8000/api/order-amount/<order_id>/` → API with computed amount
```

## Project Structure
```
myshop/
  manage.py
  myshop/
    settings.py, urls.py, wsgi.py, asgi.py
  shop/
    models.py, views.py, admin.py, serializers.py, api_views.py, api_urls.py
    migrations/
  templates/
    shop/
      product_list.html, order_form.html, order_detail.html
requirements.txt
README.md
```

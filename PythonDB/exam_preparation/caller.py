from decimal import Decimal
import os
import django
from django.db import models

# Set up Django
os.environ.setdefault("DJANGO_SETTINGS_MODULE", "orm_skeleton.settings")
django.setup()

# Import your models here
from main_app.models import Profile, Product, Order
from django.db.models import Q
# Create queries within functions
def populate_db():
    """
    Populates the database with at least two records per table for testing.
    """
    
    profile_1 = Profile.objects.create(
        full_name="Иван Иванов",
        email="ivan@example.com",
        phone_number="+359888123456",
        address="София, ул. Асен Златаров 5",
        is_active=True
    )

    profile_2 = Profile.objects.create(
        full_name="Мария Петрова",
        email="maria@example.com",
        phone_number="+359899987654",
        address="Пловдив, бул. Марица 12",
        is_active=True
    )

   
    product_1 = Product.objects.create(
        name="Лаптоп Dell XPS",
        description="Мощен лаптоп за програмисти и дизайнери.",
        price=Decimal('2499.99'),
        in_stock=10,
        is_available=True
    )

    product_2 = Product.objects.create(
        name="Безжична мишка",
        description="Ергономична оптична мишка с дълъг живот на батерията.",
        price=Decimal('45.50'),
        in_stock=50,
        is_available=True
    )

    
    order_1 = Order.objects.create(
        profile=profile_1,
        total_price=Decimal('2545.49'),
        is_completed=False
    )
    
    order_1.products.add(product_1, product_2)

    order_2 = Order.objects.create(
        profile=profile_2,
        total_price=Decimal('45.50'),
        is_completed=True
    )
    order_2.products.add(product_2)

def get_profiles(search_string=None):
    if search_string:
        profiles = Profile.objects.filter(Q(full_name__icontains=search_string) | Q(email__icontains=search_string) | Q(phone_number__icontains=search_string)).order_by('full_name')
        return "\n".join([f"Profile: {p.full_name}, email: {p.email}, phone number: {p.phone_number}, orders: {p.is_active}" for p in profiles])
    return ""

def get_loyal_profiles():
    loyal_profiles = Profile.objects.annotate(num_orders=models.Count('order')).filter(num_orders__gt=2).order_by('-num_orders')
    if not loyal_profiles:
        return ""
    return "\n".join([f"Profile: {p.full_name}, orders: {p.num_orders}" for p in loyal_profiles])

def get_last_sold_products():
    last_order = Order.objects.order_by('-creation_date').first()
    if not last_order:
        return ""
    products = last_order.products.order_by('name')
    if not products.exists():
        return ""
    products_list = [product.name for product in products]
    return f"Last sold products: {', '.join(products_list)}"

def get_top_products():
    top_products = Product.objects.annotate(num_orders=models.Count('order')).filter(num_orders__gt=0).order_by('-num_orders', 'name')[:5]
    if not top_products:
        return ""
    return "\n".join([f"Product: {p.name}, orders: {p.num_orders}" for p in top_products])

def apply_discounts():
    orders_to_update = Order.objects.annotate(num_products=models.Count('products')).filter(num_products__gt=2, is_completed=False)
    num_of_orders_updated = orders_to_update.count()
    if num_of_orders_updated > 0:
        orders_to_update.update(total_price=models.F('total_price') * Decimal('0.9')).order_by('creation_date').first()
    return f"Discount applied to {num_of_orders_updated} orders."

def complete_order():
    orders_to_complete = Order.objects.filter(is_completed=False)
    if not orders_to_complete.exists():
        return ""
    for product in orders_to_complete.products.all():
        if product.in_stock > 0:
            product.in_stock -= 1
            if product.in_stock == 0:
                product.is_available = False 
            product.save()
    orders_to_complete.update(is_completed=True)
    orders_to_complete.save()
    return f"Order has been completed!"
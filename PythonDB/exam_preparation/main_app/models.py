from decimal import Decimal

from django.db import models
from django.core.validators import MinLengthValidator, MaxLengthValidator, MinValueValidator, Count

# Create your models here.
class ProfileManager(models.Manager):
    def get_regular_customers(self):
        orders = Order.objects.annotate(num_orders=Count('order')).filter(num_orders__gt=2).order_by('-num_orders')
        return orders
    
class Profile(models.Model):
    full_name = models.CharField(validators=[
        MinLengthValidator(2),
        MaxLengthValidator(100),
        ]
    )
    email = models.EmailField()
    phone_number = models.CharField(validators=[
        MaxLengthValidator(15)
    ])
    address = models.TextField()
    is_active = models.BooleanField(default=True)
    creation_date = models.DateTimeField(auto_now_add=True)

class Product(models.Model):
    name = models.CharField(validators=[
        MaxLengthValidator(100)
        ]
    )
    description = models.TextField()
    price = models.DecimalField(max_digits=10, decimal_places=2, validators=[MinValueValidator(Decimal('0.01'))])
    in_stock = models.PositiveIntegerField(validators=[MinValueValidator(0)])
    is_available = models.BooleanField(default=True)
    creation_date = models.DateTimeField(auto_now_add=True)

class Order(models.Model):
    profile = models.ForeignKey(Profile, on_delete=models.CASCADE)
    products = models.ManyToManyField(Product)
    total_price = models.DecimalField(max_digits=10, decimal_places=2, validators=[MinValueValidator(Decimal('0.01'))])
    creation_date = models.DateTimeField(auto_now_add=True)
    is_completed = models.BooleanField(default=False)

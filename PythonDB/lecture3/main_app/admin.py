from django.contrib import admin
from decimal import Decimal

# Register your models here.

from main_app.models import Product

# admin.site.register(Product)

@admin.register(Product)
class ProductAdmin(admin.ModelAdmin):
    # list_display = ('name', 'price', 'description', 'discount')
    # list_filter = ('price', 'category')
    # search_fields = ('category', 'name', 'description')

    # # fields = (('name', 'price'), 'description')
    # fieldsets = (
    #     ('Personal', {'fields': ('name',)}),
    #     ('Information', {'fields': ('price', 'supplier', 'barcode')}),
    # )
    list_display = ('name', 'category', 'price', 'created_on')
    search_fields = ('name', 'category', 'supplier')
    list_filter = ('category', 'supplier')
    fieldsets = (
        ('General Information', {'fields': ('name', 'description', 'price', 'barcode')}),
        ('Categorization', {'fields': ('category', 'supplier')})
    )
    date_hierarchy = 'created_on'
    def discount(self, obj):
        return obj.price * Decimal('0.8')  # Example: 20% discount
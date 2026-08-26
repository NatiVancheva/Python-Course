from django.db import models

# Create your models here.

class Task(models.Model):
    title = models.CharField(max_length=200)
    description = models.TextField(null=False)
    days = models.PositiveIntegerField()
    price = models.DecimalField(max_digits=10, decimal_places=2)
    start = models.DateTimeField(auto_now_add=True)
    updated = models.DateTimeField(auto_now=True)


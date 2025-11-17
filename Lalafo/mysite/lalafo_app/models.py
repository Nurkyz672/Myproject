from django.db import models
from phonenumber_field.modelfields import PhoneNumberField


class Category(models.Model):
    category_name = models.CharField(max_length=30, unique=True)



class Product(models.Model):
    product_name = models.CharField(max_length=60)
    price = models.PositiveIntegerField()
    product_type = models.BooleanField()
    phone_number = PhoneNumberField()
    description = models.TextField()
    created = models.DateField(auto_now_add=True)
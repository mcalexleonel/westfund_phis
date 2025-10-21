""" from turtle import position """
from django.db import models
from django.contrib.auth.models import User

class Customer(models.Model):
    user = models.OneToOneField(User, on_delete=models.CASCADE)
    name = models.CharField(max_length=100, blank=True, null=True)
    email = models.EmailField(max_length=250, blank=True, null=True, default='sample@default.com') 
    phone = models.CharField(max_length=255, blank=False, unique=True)
    countryOption = models.CharField(max_length=50, blank=True, null=True, default='Australia') 
    cityOption = models.CharField(max_length=50, blank=True, null=True) 
    company = models.CharField(max_length=255, blank=True, null=True)
    position = models.CharField(max_length=255, blank=True, null=True)
    join = models.CharField(max_length=255, blank=True, null=True)
    status = models.CharField(max_length=255, blank=True, null=True)
    image = models.ImageField(default='customer/default.jpg', upload_to='customer')

    class Meta:
        db_table = 'customers'


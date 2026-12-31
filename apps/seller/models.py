from django.db import models
from apps.accounts.models import SellerProfile
from apps.core.models import Grocery,Island


class Shop(models.Model):
    seller = models.OneToOneField(SellerProfile, on_delete=models.CASCADE, related_name='shop')
    shop_name = models.CharField(max_length=150)
    additional_number = models.CharField(max_length=15, blank=True, null=True)
    address_1 = models.CharField(max_length=255)
    address_2 = models.CharField(max_length=255, blank=True)
    address_3 = models.CharField(max_length=255, blank=True)
    island = models.ForeignKey(Island, on_delete=models.CASCADE, related_name='shop')
    registration_no = models.CharField(max_length=100, blank=True, null=True)
    
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        verbose_name_plural = 'Shops'

    def __str__(self):
        return self.shop_name

class SellingQuantity(models.Model):
    pass


class Inventory(models.Model):
    grocery = models.ForeignKey(Grocery, on_delete=models.PROTECT, related_name='products')
    shop = models.ForeignKey(Shop, on_delete=models.CASCADE, related_name='products')
    local_name = models.CharField(max_length=150, blank=True)
    stock = models.DecimalField(default=0, blank=False)

    is_active = models.BooleanField(default=True)

    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)
    
    class Meta:
        verbose_name_plural = 'Products'

    def __str__(self):
        return self.grocery.name



from django.contrib import admin
from .models import *


@admin.register(Shop)
class ShhopsAdmin(admin.ModelAdmin):
    list_display = ('shop_name', 'seller', 'island', 'registration_no', 'created_at', 'updated_at' )

@admin.register(Product)
class ProductAdmin(admin.ModelAdmin):
    list_display = ('grocery', )
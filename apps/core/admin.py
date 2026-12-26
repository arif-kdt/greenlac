from django.contrib import admin
from .models import *




@admin.register(Category)
class CategoryAdmin(admin.ModelAdmin):
    list_display = ('name','is_active', 'created_at', 'updated_at')
    search_fields = ('name',)
    


@admin.register(Grocery)
class GroceryAdmin(admin.ModelAdmin):
    list_display = ('name','category','is_active', 'is_perishable', 'created_at', 'updated_at')
    list_filter = ('category','is_active', 'is_perishable')
    search_fields = ('name',)


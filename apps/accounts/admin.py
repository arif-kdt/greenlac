from django.contrib import admin
from .models import *

@admin.register(SellerProfile)
class CustomerProfileAdmin(admin.ModelAdmin):
    list_display = ('user', 'is_approved')
    list_filter = ('is_approved',)
    search_fields = ('user__email',)


@admin.register(CustomerProfile)
class CustomerProfileAdmin(admin.ModelAdmin):
    list_display = ('id', 'user')
    search_fields = ('user__email',)



from django.urls import path
from . import views

app_name = 'seller'

urlpatterns = [
    path('register_shop/', views.register_shop, name='register_shop'),
    path('seller_dashboard/', views.seller_dashboard, name='seller_dashboard'),
]

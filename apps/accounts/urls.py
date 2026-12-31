from django.urls import path
from . import views

app_name = 'accounts'

urlpatterns = [
    ########################## Customer #######################

    path('customer-registration/', views.customer_registration, name='customer_registration'),
    path('customer-login/', views.customer_login, name='customer_login'),
    path('customer-logout/', views.customer_logout, name='customer_logout'),


########################## Seller #######################

    path('seller-registration/', views.seller_registration, name='seller_registration'),
    path('seller-login/', views.seller_login, name='seller_login'),
    path('seller-logout/', views.seller_logout, name='seller_logout'),
    
]
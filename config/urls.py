from django.contrib import admin
from django.urls import path,include

urlpatterns = [
    path('GreenLac-Beeja/', admin.site.urls),
    path('', include('apps.core.urls')),
    path('accounts/', include('apps.accounts.urls')),
    path('seller/', include('apps.seller.urls')),
]

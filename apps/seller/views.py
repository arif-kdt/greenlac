from django.shortcuts import render,redirect
from django.contrib import messages

from apps.accounts.models import SellerProfile
from .models import *


# REGISTER SHOP

def register_shop(request):

    seller = SellerProfile.objects.filter(
        user=request.user,
        is_active=True
    ).first()

    if not seller:
        messages.error(request, 'Please register as a seller first.')
        return redirect('accounts:seller_registration')

    if hasattr(seller, 'shop'):
        messages.info(request, 'Your shop is already registered.')
        return redirect('accounts:seller_dashboard')

    if request.method == 'POST':

        shop_name = request.POST.get('shop_name', '').strip()
        additional_number = request.POST.get('additional_number', '').strip()
        address_1 = request.POST.get('address_1', '').strip()
        address_2 = request.POST.get('address_2', '').strip()
        address_3 = request.POST.get('address_3', '').strip()
        island = request.POST.get('island', '').strip()
        pincode = request.POST.get('pincode', '').strip()
        registration_no = request.POST.get('registration_no', '').strip()

        if not all([shop_name, address_1, island, pincode]):
            messages.error(request, 'Please fill in all required fields.')
            return redirect('accounts:register_shop')

        Shop.objects.create(
            seller=seller,
            shop_name=shop_name,
            additional_number=additional_number or None,
            address_1=address_1,
            address_2=address_2,
            address_3=address_3,
            island=island,
            pincode=pincode,
            registration_no=registration_no or None
        )

        messages.success(
            request,
            'Shop registered successfully! Please wait for admin approval.'
        )

        return redirect('accounts:seller_login')

    return render(request, 'accounts/register_shop.html')


# SELLER DASHBOARD

# def seller_dashboard(request):

    # seller = SellerProfile.objects.filter(user=request.user, is_active=True, is_approved=True).first()

    # if not seller:
    #     messages.error(request, 'You are not authorised to access this page.')
    #     return redirect('accounts:seller_login')

    # return render(request, 'accounts/seller_dashboard.html', {'seller': seller})

def seller_dashboard(request):
    return render(request, 'seller/seller_dashboard.html')
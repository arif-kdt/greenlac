
from django.shortcuts import render, redirect
from django.contrib.auth.models import User
from django.contrib.auth import authenticate, login, logout
from django.contrib import messages
from django.db import transaction, IntegrityError
from .models import CustomerProfile, SellerProfile

# CUSTOMER REGISTRATION
def customer_registration(request):
    if request.method == 'POST':
        first_name = request.POST.get('first_name', '').strip()
        last_name = request.POST.get('last_name', '').strip()
        phone = request.POST.get('phone', '').strip()
        email = request.POST.get('email', '').strip().lower()
        password = request.POST.get('password', '')
        confirm_password = request.POST.get('confirm_password', '')

        if not all([first_name, last_name, phone, email, password, confirm_password]):
            messages.error(request, 'Please fill in all fields.')
            return redirect('accounts:customer_registration')
        if password != confirm_password:
            messages.error(request, 'Passwords do not match.')
            return redirect('accounts:customer_registration')
        if len(password) < 8:
            messages.error(request, 'Password must contain at least 8 characters.')
            return redirect('accounts:customer_registration')
        if User.objects.filter(email__iexact=email).exists():
            messages.error(request, 'Email is already registered. Please login or use another email.')
            return redirect('accounts:customer_registration')
        if CustomerProfile.objects.filter(phone=phone).exists():
            messages.error(request, 'This phone number is already registered as a customer.')
            return redirect('accounts:customer_registration')

        try:
            with transaction.atomic():
                user = User.objects.create_user(
                    username=email,
                    first_name=first_name,
                    last_name=last_name,
                    email=email,
                    password=password
                )
                CustomerProfile.objects.create(user=user, phone=phone)

            login(request, user)
            messages.success(request, 'Your customer account has been created successfully!')
            return redirect('/')

        except IntegrityError:
            messages.error(request, 'Email or phone number is already registered.')
            return redirect('accounts:customer_registration')
        except Exception:
            messages.error(request, 'Registration failed. Please try again.')
            return redirect('accounts:customer_registration')

    return render(request, 'accounts/customer_registration.html')


# CUSTOMER LOGIN
def customer_login(request):
    if request.method == 'POST':
        login_id = request.POST.get('login_id', '').strip()
        password = request.POST.get('password', '')

        if not login_id or not password:
            messages.error(request, 'Please enter your email/phone and password.')
            return redirect('accounts:customer_login')

        if '@' in login_id:
            username = login_id.lower()
        else:
            customer = CustomerProfile.objects.filter(
                phone=login_id,
                is_active=True
            ).select_related('user').first()

            if customer is None:
                messages.error(request, 'No active customer account found with this phone number.')
                return redirect('accounts:customer_login')
            username = customer.user.username

        user = authenticate(request, username=username, password=password)

        if user is not None:
            customer = CustomerProfile.objects.filter(user=user, is_active=True).first()

            if customer is None:
                messages.error(request, 'Customer account is inactive or not found.')
                return redirect('accounts:customer_login')

            login(request, user)
            messages.success(request, 'Welcome back!')
            return redirect('/')

        messages.error(request, 'Invalid email/phone or password.')
        return redirect('accounts:customer_login')

    return render(request, 'accounts/customer_login.html')


# CUSTOMER LOGOUT
def customer_logout(request):
    logout(request)
    messages.success(request, 'You have been logged out.')
    return redirect('accounts:customer_login')


# SELLER REGISTRATION
def seller_registration(request):
    if request.method == 'POST':
        first_name = request.POST.get('first_name', '').strip()
        last_name = request.POST.get('last_name', '').strip()
        phone = request.POST.get('phone', '').strip()
        email = request.POST.get('email', '').strip().lower()
        password = request.POST.get('password', '')
        confirm_password = request.POST.get('confirm_password', '')

        if not all([first_name, last_name, phone, email, password, confirm_password]):
            messages.error(request, 'Please fill in all fields.')
            return redirect('accounts:seller_registration')
        if password != confirm_password:
            messages.error(request, 'Passwords do not match.')
            return redirect('accounts:seller_registration')
        if len(password) < 8:
            messages.error(request, 'Password must contain at least 8 characters.')
            return redirect('accounts:seller_registration')
        if SellerProfile.objects.filter(phone=phone).exists():
            messages.error(request, 'This phone number is already registered as a seller.')
            return redirect('accounts:seller_registration')

        try:
            with transaction.atomic():
                user = User.objects.filter(email__iexact=email).first()

                if user:
                    if not user.check_password(password):
                        messages.error(request, 'This email already exists. Please use the password of your existing account.')
                        return redirect('accounts:seller_registration')

                    is_customer = CustomerProfile.objects.filter(user=user).exists()

                    if not is_customer:
                        messages.error(request, 'This email is already registered. Please use another email.')
                        return redirect('accounts:seller_registration')
                else:
                    user = User.objects.create_user(
                        username=email,
                        first_name=first_name,
                        last_name=last_name,
                        email=email,
                        password=password
                    )

                SellerProfile.objects.create(user=user, phone=phone)

            login(request, user)
            messages.success(request, 'Seller account created! Please register your shop.')
            return redirect('accounts:register_shop')

        except IntegrityError:
            messages.error(request, 'Seller registration failed. Email or phone number may already be registered.')
            return redirect('accounts:seller_registration')
        except Exception:
            messages.error(request, 'Seller registration failed. Please try again.')
            return redirect('accounts:seller_registration')

    return render(request, 'accounts/seller_registration.html')


# SELLER LOGIN
def seller_login(request):
    if request.method == 'POST':
        login_id = request.POST.get('login_id', '').strip()
        password = request.POST.get('password', '')

        if not login_id or not password:
            messages.error(request, 'Please enter your email/phone and password.')
            return redirect('accounts:seller_login')

        if '@' in login_id:
            username = login_id.lower()
        else:
            seller = SellerProfile.objects.filter(
                phone=login_id,
                is_active=True
            ).select_related('user').first()

            if seller is None:
                messages.error(request, 'No active seller account found with this phone number.')
                return redirect('accounts:seller_login')
            username = seller.user.username

        user = authenticate(request, username=username, password=password)

        if user is not None:
            seller = SellerProfile.objects.filter(user=user, is_active=True).first()

            if seller is None:
                messages.error(request, 'Seller account is inactive or not found.')
                return redirect('accounts:seller_login')
            if not seller.is_approved:
                messages.warning(request, 'Your seller account is awaiting admin approval.')
                return redirect('accounts:seller_login')
            if not hasattr(seller, 'shop'):
                login(request, user)
                messages.warning(request, 'Please complete your shop registration.')
                return redirect('accounts:register_shop')

            login(request, user)
            messages.success(request, 'Welcome to your seller dashboard!')
            return redirect('accounts:seller_dashboard')

        messages.error(request, 'Invalid email/phone or password.')
        return redirect('accounts:seller_login')

    return render(request, 'accounts/seller_login.html')


# SELLER LOGOUT
def seller_logout(request):
    logout(request)
    messages.success(request, 'You have been logged out.')
    return redirect('accounts:seller_login')

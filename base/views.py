from django.shortcuts import render

from django.shortcuts import render, redirect
from django.contrib.auth import authenticate, login
from django.contrib.auth.decorators import login_required
from .models import Product, UserProfile

def home(request):
    return render(request, 'index.html')

def product(request):
    products = Product.objects.all()
    return render(request, 'product.html', {'products': products})

@login_required
def profile(request):
    try:
        profile = UserProfile.objects.get(user=request.user)
    except UserProfile.DoesNotExist:
        profile = None
    return render(request, 'profile.html', {'profile': profile})

def user_login(request):
    if request.method == 'POST':
        username = request.POST.get('username')
        password = request.POST.get('password')
        user = authenticate(request, username=username, password=password)
        if user is not None:
            login(request, user)
            return redirect('home')
        else:
            return render(request, 'authenticate.html', {'error': 'نام کاربری یا رمز عبور اشتباه است'})
    return render(request, 'authenticate.html')
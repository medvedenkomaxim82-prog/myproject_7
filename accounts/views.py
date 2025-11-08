from django.shortcuts import render, redirect
from django.contrib.auth.models import User
from django.contrib.auth import authenticate, login, logout
from django.contrib import messages
from django.contrib.auth.decorators import login_required, user_passes_test
from .models import Product
from .forms import ProductForm

def home(request):
    return render(request, 'accounts/home.html')

def products(request):
    all_products = Product.objects.all()
    return render(request, 'accounts/products.html', {'products': all_products})

def register(request):
    if request.method == 'POST':
        username = request.POST['username']
        email = request.POST['email']
        password = request.POST['password']
        confirm = request.POST['confirm']
        if password == confirm:
            if User.objects.filter(username=username).exists():
                messages.error(request, 'Ім’я вже зайняте!')
            else:
                User.objects.create_user(username=username, email=email, password=password)
                messages.success(request, 'Реєстрація успішна!')
                return redirect('login')
        else:
            messages.error(request, 'Паролі не співпадають!')
    return render(request, 'accounts/register.html')

def login_view(request):
    if request.method == 'POST':
        username = request.POST['username']
        password = request.POST['password']
        user = authenticate(request, username=username, password=password)
        if user is not None:
            login(request, user)
            return redirect('products')
        else:
            messages.error(request, 'Невірні дані!')
    return render(request, 'accounts/login.html')

@login_required
def logout_view(request):
    logout(request)
    return redirect('home')

def admin_register(request):
    if request.method == 'POST':
        username = request.POST['username']
        email = request.POST['email']
        password = request.POST['password']
        confirm = request.POST['confirm']
        if password == confirm:
            User.objects.create_superuser(username=username, email=email, password=password)
            messages.success(request, 'Адміністратор створений!')
            return redirect('login')
        else:
            messages.error(request, 'Паролі не співпадають!')
    return render(request, 'accounts/admin_register.html')

@user_passes_test(lambda u: u.is_superuser)
def add_product(request):
    if request.method == 'POST':
        form = ProductForm(request.POST, request.FILES)
        if form.is_valid():
            form.save()
            messages.success(request, 'Товар додано!')
            return redirect('products')
    else:
        form = ProductForm()
    return render(request, 'accounts/add_product.html', {'form': form})

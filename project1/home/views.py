from django.views.decorators.csrf import csrf_exempt
from django.shortcuts import render, redirect
from .models import Department, Doctors
from .forms import BookingForm
from django.contrib.auth.models import User
from django.contrib.auth import authenticate, login, logout
from django.contrib import messages
from django.contrib.auth.decorators import login_required

# ---------------- Registration -----------------
def register_user(request):
    if request.method == 'POST':
        username = request.POST['username']
        email = request.POST['email']
        password = request.POST['password']
        confirm = request.POST['confirm']

        if password != confirm:
            messages.error(request, 'Passwords do not match!')
            return render(request, 'register.html')

        if User.objects.filter(username=username).exists():
            messages.error(request, 'Username already taken')
            return render(request, 'register.html')

       
        user = User.objects.create_user(username=username, email=email, password=password)
        user.save()
        messages.success(request, 'Account created! Please login.')
        return redirect('login')

    return render(request, 'register.html')

@csrf_exempt
def login_user(request):
    if request.method == 'POST':
        username = request.POST['username']
        password = request.POST['password']

        user = authenticate(request, username=username, password=password)
        if user is not None:
            login(request, user)
            if user.is_superuser:
                return redirect('/admin/')  # Admin goes to Django admin
            else:
                return redirect('home')    # Normal user goes to index/home
        else:
            messages.error(request, 'Invalid username or password')

    return render(request, 'login.html')


def logout_user(request):
    logout(request)
    messages.success(request, 'Logged out successfully.')
    return redirect('login')


def index(request):
    return render(request, 'index.html')

def about(request):
    return render(request, 'about.html')

@login_required(login_url='login')
def booking(request):
    if request.method == 'POST':
        form = BookingForm(request.POST)
        if form.is_valid():
            form.save()
            return render(request, 'confirmation.html')
    else:
        form = BookingForm()
    return render(request, 'booking.html', {'form': form})

def doctors(request):
    return render(request, 'doctors.html', {'doctors': Doctors.objects.all()})

def department(request):
    return render(request, 'department.html', {'dept': Department.objects.all()})

def contact(request):
    return render(request, 'contact.html')

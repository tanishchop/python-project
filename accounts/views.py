from django.shortcuts import render, redirect
from django.contrib.auth.decorators import login_required
from django.contrib import messages
from django.db import IntegrityError
from .forms import UserRegistrationForm
from .ngo_forms import NGORegistrationForm

def register(request):
    if request.method == 'POST':
        form = UserRegistrationForm(request.POST)
        if form.is_valid():
            try:
                form.save()
                messages.success(request, 'Registration successful. Please login.')
                return redirect('login')
            except IntegrityError:
                messages.error(request, 'Username or email already exists')
    else:
        form = UserRegistrationForm()
    return render(request, 'registration/register.html', {'form': form})

def ngo_register(request):
    if request.method == 'POST':
        form = NGORegistrationForm(request.POST)
        if form.is_valid():
            try:
                form.save()
                messages.success(request, 'NGO Registration successful. Please login.')
                return redirect('login')
            except IntegrityError:
                messages.error(request, 'Username, email or registration number already exists')
    else:
        form = NGORegistrationForm()
    return render(request, 'registration/ngo_register.html', {'form': form})

@login_required
def profile(request):
    return render(request, 'registration/profile.html')

from django.shortcuts import render, redirect
from django.contrib import messages
from django.contrib.auth import authenticate, login, logout
from django.contrib.auth.decorators import login_required
from django.contrib.auth import get_user_model

from .forms import (
    StudentRegistrationForm, StaffRegistrationForm, AdminRegistrationForm
)

User = get_user_model()

def home(request):
    return render(request, "home.html")

def student_register(request):
    form = StudentRegistrationForm(request.POST or None)
    if request.method == "POST" and form.is_valid():
        form.save()
        messages.success(request, "Student account created. Please login.")
        return redirect('student_login')
    return render(request, "auth/register_student.html", {"form": form})

def staff_register(request):
    form = StaffRegistrationForm(request.POST or None)
    if request.method == "POST" and form.is_valid():
        form.save()
        messages.success(request, "Staff account created. Please login.")
        return redirect('staff_login')
    return render(request, "auth/register_staff.html", {"form": form})

def admin_register(request):
    form = AdminRegistrationForm(request.POST or None)
    if request.method == "POST" and form.is_valid():
        form.save()
        messages.success(request, "Admin account created. Please login.")
        return redirect('admin_login')
    return render(request, "auth/register_admin.html", {"form": form})

# Login views (simple)
def student_login(request):
    if request.method == "POST":
        username = request.POST.get('username'); password = request.POST.get('password')
        user = authenticate(request, username=username, password=password)
        if user and getattr(user, 'role', None) == 'student':
            login(request, user); return redirect('complaints:student_dashboard')
        messages.error(request, "Invalid credentials or not a student account.")
    return render(request, "auth/login_student.html")

def staff_login(request):
    if request.method == "POST":
        username = request.POST.get('username'); password = request.POST.get('password')
        user = authenticate(request, username=username, password=password)
        if user and getattr(user, 'role', None) == 'staff':
            login(request, user); return redirect('complaints:staff_dashboard')
        messages.error(request, "Invalid credentials or not a staff account.")
    return render(request, "auth/login_staff.html")

def admin_login(request):
    if request.method == "POST":
        username = request.POST.get('username'); password = request.POST.get('password')
        user = authenticate(request, username=username, password=password)
        if user and getattr(user, 'role', None) == 'admin':
            login(request, user); return redirect('complaints:admin_dashboard')
        messages.error(request, "Invalid credentials or not an admin account.")
    return render(request, "auth/login_admin.html")

def user_logout(request):
    logout(request); return redirect('home')

@login_required
def redirect_dashboard(request):
    role = getattr(request.user, 'role', None)
    if role == 'student':
        return redirect('complaints:student_dashboard')
    if role == 'staff':
        return redirect('complaints:staff_dashboard')
    if role == 'admin':
        return redirect('complaints:admin_dashboard')
    return redirect('home')

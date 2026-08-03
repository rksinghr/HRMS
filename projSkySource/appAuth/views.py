from django.shortcuts import render, redirect
from django.contrib import messages
from django.contrib.auth.models import User
from django.contrib.auth import authenticate, login, logout

from appEmp import signals
from .forms import LoginForm, registerEmp
from .models import ActivityLog
from appEmp.models import empProfile

def home_view(request):
    return render(request, "home.html")

def login_view(request):
    form = LoginForm(request.POST or None)
    if request.method == "POST":
        if form.is_valid():
            username = form.cleaned_data["username"]
            password = form.cleaned_data["password"]
            user = authenticate(username=username, password=password)
        if user is not None:
            # A backend authenticated the credentials
            login(request, user)
            log_entry = ActivityLog(user=user, action="User logged in", ip_address=request.META.get('REMOTE_ADDR'), user_agent=request.META.get('HTTP_USER_AGENT'))
            log_entry.save()
            return redirect("dashboard")
        else:
            # No backend authenticated the credentials
            return render(request, "login_failed.html", {"error": "Invalid credentials"})
    return render(request, "appAuth/login.html")

def register_view(request):
    form = registerEmp(request.POST or None)
    if request.method == "POST":
        if form.is_valid():
            first_name = form.cleaned_data["first_name"]
            last_name = form.cleaned_data["last_name"]
            email = form.cleaned_data["email"]
            username = form.cleaned_data["username"]
            password = form.cleaned_data["password"]
            if User.objects.filter(username=username).exists():
                return render(request, "appAuth/register_failed.html", {"error": "Username already exists"})

        user = User.objects.create_user(
            username=username,
            email=email,
            password=password,
            first_name=first_name,
            last_name=last_name,
        )
        emp_profile = empProfile.objects.filter(user=user).first()
        # return render(request, "appAuth/register_success.html", {"user": user})
        return redirect("editProfile", uuid=emp_profile.uuid)
    return render(request, "appAuth/register.html", {"form": form})

def dashboard_view(request):
    if not request.user.is_authenticated:
        return render(request, "appAuth/login.html", {"error": "You must be logged in to view the dashboard"})
    # return redirect("dashboard")  # Redirect to the dashboard URL
    return render(request, "dashboard.html", {"user": request.user})

def logout_view(request):
    log_entry = ActivityLog(user=request.user, action="User logged out", ip_address=request.META.get('REMOTE_ADDR'), user_agent=request.META.get('HTTP_USER_AGENT'))
    log_entry.save()
    logout(request)
    return redirect("login")
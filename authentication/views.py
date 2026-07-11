from django.shortcuts import render, redirect
from django.contrib.auth.forms import UserCreationForm, AuthenticationForm
from django.contrib.auth import login, logout
from django.contrib.auth.decorators import login_required


# Home Page
def home(request):
    return render(request, 'home.html')


# User Registration
def register(request):

    if request.method == "POST":
        form = UserCreationForm(request.POST)

        if form.is_valid():
            form.save()
            return redirect('login')

    else:
        form = UserCreationForm()

    return render(request, 'register.html', {'form': form})


# User Login
def login_user(request):

    if request.method == "POST":

        form = AuthenticationForm(data=request.POST)

        if form.is_valid():
            user = form.get_user()
            login(request, user)
            return redirect('dashboard')

    else:
        form = AuthenticationForm()

    return render(request, 'login.html', {'form': form})


# Dashboard (Only Logged-in Users)
@login_required(login_url='login')
def dashboard(request):

    context = {
        "is_admin": request.user.is_superuser,
        "username": request.user.username,
    }

    return render(request, "dashboard.html", context)

# User Logout
def logout_user(request):
    logout(request)
    return render(request, "logout.html")
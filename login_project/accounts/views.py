from django.shortcuts import render

# Create your views here.
from django.shortcuts import render, redirect
from django.contrib.auth.models import User
from django.contrib.auth import authenticate, login, logout
from django.contrib import messages

def register(request):
    if request.method == 'POST':
        username = request.POST['username']
        email = request.POST['email']
        password = request.POST['password']
        if User.objects.filter(username=username).exists():
            messages.error(request, "Username already exists")
            return redirect('register')
        user = User.objects.create_user(username=username, email=email, password=password)
        user.save()
        messages.success(request, "User registered successfully")
        return redirect('login')
    return render(request, 'accounts/register.html')

from django.shortcuts import render, redirect
from django.contrib.auth import authenticate, login, logout
from django.contrib.auth.decorators import login_required
from django.contrib import messages


def login_user(request):
    if request.method == 'POST':
        username = request.POST['username']
        password = request.POST['password']
        user = authenticate(request, username=username, password=password)
        if user is not None:
            login(request, user)
            # ✅ If superuser → go to Django Admin
            if user.is_superuser:
                return redirect('/admin/')
            else:
                return redirect('dashboard')  # Normal user dashboard
        else:
            messages.error(request, "Invalid credentials")
            return redirect('login')
    return render(request, 'accounts/login.html')

def logout_user(request):
    logout(request)
    return redirect('login')

@login_required(login_url='login')
def dashboard(request):
    return render(request, 'accounts/dashboard.html')


from django.contrib.auth.decorators import login_required, permission_required
from django.shortcuts import render, redirect
from django.contrib import messages


@login_required(login_url='login')
@permission_required('app_name.can_publish', raise_exception=True)
def publish_article(request):
    return render(request, 'accounts/publish.html')



@login_required(login_url='login')
def special_dashboard(request):
    if request.user.is_superuser:
        return render(request, 'accounts/admin_dashboard.html')
    elif request.user.is_staff:
        return render(request, 'accounts/staff_dashboard.html')
    else:
        messages.error(request, "You don't have permission to view this page")
        return redirect('dashboard')

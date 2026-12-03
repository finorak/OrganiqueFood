from django.shortcuts import render, redirect
from django.contrib.auth.models import User
from django.contrib.auth import login, logout, authenticate

from django.contrib import messages

def userLogin(request):
    if request.method == "POST":
        username = request.POST.get("username")
        password = request.POST.get("password")
        user = authenticate(request, username=username, password=password)
        if user is not None:
            login(request, user)
            return redirect("/")
        else:
            messages.error(request, "Username or Password is incorrect")

    return render(request, "accountManager/login.html")

def userRegister(request):
    if request.method == "POST":
        email = request.POST.get("email")
        username = request.POST.get("username")
        password = request.POST.get("password")
        password1 = request.POST.get("password1")
        if len(password) < 8 or password != password1:
            messages.error(request, "Password  To Short")
            return redirect("user-login")
        else:
            user = User.objects.create_user(email, username, password)
            user.save()
            return redirect("user-login")
    return render(request, "accountManager/register.html")

def userLogout(request):
    logout(request)
    return redirect("user-login")
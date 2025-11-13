from django.shortcuts import render, redirect
from django.http import HttpResponse
from .models import Sale

from django.contrib.auth.models import User
from django.contrib.auth import *
from django.contrib.messages import error

# Create your views here.

def  index(httpRequest) :
    sales =  Sale.objects.all();

    return render(httpRequest ,  "index.html"  ,  {"sales" :  sales}) 


def front_logout(request):
    logout(request)
    return redirect("login"); 
def onboard(request):  

    print("preparing auth   ...")

    if request.user.is_authenticated:
        return redirect('index')
    if request.method == "POST":    
        
            login_email = request.POST["login_email"] 
            login_password = request.POST["login_password"]

            if not User.objects.filter(email = login_email).exists():
                error(request , "No registered accounts with that email address.")
                return  redirect ("login")
            else:
                target_user =  User.objects.get(email=login_email)
                auth_pass = target_user.check_password(login_password)
                if auth_pass:
                    login(request , target_user)
                    return redirect ('index')
                else:
                     error(request,  "Password entered for that account is invalid.")
        
    return render(request , "onboard.html")
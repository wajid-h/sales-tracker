from django.shortcuts import render
from django.http import HttpResponse
from .models import Sale
# Create your views here.

def  index(httpRequest) :
    sales =  Sale.objects.all();

    return render(httpRequest ,  "index.html"  ,  {"sales" :  sales}) 


def onboard(httpRequest):
    
    return render(httpRequest , "onboard.html")
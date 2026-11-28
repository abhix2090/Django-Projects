from django.shortcuts import render

# Create your views here.

def Child1(request):
    response=render(request,"Child.html")
    return response

def Exl(request):
    response=render(request,"Temp.html")
    return response

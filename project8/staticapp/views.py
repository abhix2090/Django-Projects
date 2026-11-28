from django.shortcuts import render

# Create your views here.

def view5(request):
    response=render(request,"image.html")
    return response

from django.shortcuts import render
from django.http import HttpResponse
# Create your views here.

def home_view(request):
    print('This is views function')
    return HttpResponse("<h1>This is home page view ,,.</h1>")
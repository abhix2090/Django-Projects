from django.shortcuts import render
from django.http import HttpResponse
# Create your views here.
def mymiddleware_view(request):
    msg="<h1>This is my middlewarre projectsssssss......................</h1>"
    return HttpResponse(msg)
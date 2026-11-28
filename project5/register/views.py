from django.shortcuts import render
from django.http import HttpResponse

# Create your views here.
def home(request):
    response=render(request,"register.html")
    return response

def register(request):
    name=request.POST.get("name")
    uname=request.POST.get("uname")
    pwd=request.POST.get("pwd")
    output=f'''<HTML>
    <body>
    <h2>{uname}, Registered Successfully</h2>
    </body></html>'''
    response=HttpResponse(output)
    return response
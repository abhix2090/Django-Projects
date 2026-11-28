from django.shortcuts import render
from django.db import connection
# Create your views here.

def insert_book(request):
    bid=request.POST.get("bid")
    bname=request.POST.get("bname")
    c=connection.cursor()
    c.execute("insert into books values(%s,%s)",params=(bid,bname))
    response=render(request,"books.html",context={'msg':'Book is saved'})
    return response

def home(request):
    response=render(request,"books.html")
    return response
from django.shortcuts import render
from app.forms import Person

# Create your views here.

def person_view(request):
    msg=""
    if request.method=="POST":
        form=Person(request.POST)
        if form.is_valid():
            msg="Data is valid"
        else:
            response=render(request,"pet.html",context={'form':form})
            return response
        
    form=Person()
    response=render(request,"pet.html",context={'form':form,'msg':msg})
    return response
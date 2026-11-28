from django.shortcuts import render
from formapp.forms import RegForm
from formapp.models import userregister
# Create your views here.

def reg(request):
    msg=""
    if request.method=="POST":
        form=RegForm(request.POST)
        if form.is_valid():
            name = form.cleaned_data['name']
            uname = form.cleaned_data['uname']
            password = form.cleaned_data['password']

            userregister.objects.create(name=name,uname=uname,password=password)
            msg="User Created Successfully"

        else:
            response=render(request,"reg_temp.html",context={'form':form})
            return response 



    form=RegForm()
    response=render(request,"reg_temp.html",context={'form':form})
    return response
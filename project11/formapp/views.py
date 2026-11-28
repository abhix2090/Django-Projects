from django.shortcuts import render
from formapp.models import usersreg
from formapp.forms import Regform

def Reg_view(request):
    msg = ""

    if request.method == "POST":
        form = Regform(request.POST)

        if form.is_valid():
            name = form.cleaned_data["name"]
            uname = form.cleaned_data["uname"]
            password = form.cleaned_data["password"]

            user = usersreg(name=name,uname=uname,password=password)
            user.save()
            msg = "User Created"
            form = Regform()

    else:
        form = Regform()

    return render(request, "reg_temp.html", {"form": form,"msg": msg})
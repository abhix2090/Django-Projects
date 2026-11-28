from django.shortcuts import render
from django.http import HttpResponse

def home(request):
    return render(request, "home.html")


def calc(request):
    request.session["n1"] = request.GET.get("t1")
    request.session["n2"] = request.GET.get("t2")
    return render(request, "calc.html")


def calculate(request):
    num1 = int(request.session.get("n1"))
    num2 = int(request.session.get("n2"))

    if request.GET.get("add"):
        result = num1 + num2

    elif request.GET.get("sub"):
        result = num1 - num2

    return HttpResponse(f"<h2>Result = {result}</h2>")
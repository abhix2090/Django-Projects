from django.shortcuts import render
from appp.forms import Student
from django.http import HttpResponse


# Create your views here.

def student_view(request):

    if request.method == "POST":
        form = Student(request.POST)

        if form.is_valid():
            msg = "Data Saved"
            return HttpResponse(msg)

    else:
        form = Student()

    return render(request, "Stud_temp.html", {"form": form})


def student1_view(request):

    if request.method == "POST":
        form = Student(request.POST)

        if form.is_valid():
            msg = "Data Save - Student 1"
            return HttpResponse(msg)

    else:
        form = Student()

    return render(request, "Stud1_temp.html", {"form": form})
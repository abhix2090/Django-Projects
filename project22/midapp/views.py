from django.shortcuts import render
from django.views import View
from django.views.generic import ListView

from midapp.models import Student
from midapp.forms import StudentForm


class CreateStudentView(View):

    def get(self, request):
        form = StudentForm()
        return render(request, "stud.html", {'form': form})

    def post(self, request):
        form = StudentForm(request.POST, request.FILES)

        if form.is_valid():
            form.save()
            msg = "Form Saved Successfully"
            form = StudentForm()      # Clear the form after saving
            return render(request, "stud.html", {'form': form,'msg': msg})

        return render(request, "stud.html", {'form': form})


class StudentListView(ListView):
    model = Student
    context_object_name = "student"
    template_name = "studall.html"
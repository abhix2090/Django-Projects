from django.shortcuts import render
from app.models import Employee

def home_view(request):
    return render(request, "emp.html")


def emp_range(request):
    min_sal = request.GET.get('min')
    max_sal = request.GET.get('max')

    qs = Employee.objects.none()

    if min_sal and max_sal:
        qs = Employee.objects.filter(
            sal__gte=min_sal,
            sal__lte=max_sal
        )

    return render(request, "emp.html", {'qs': qs})


def filter_job_view(request):
    val = request.GET.get('job')
    qs = Employee.objects.filter(job=val)
    return render(request, "emp.html", {'qs': qs})
from django.shortcuts import render
from .models import Employee
# Create your views here.
def emp_views(request):
    emp_list=Employee.objects.all()
    my_dict={'emp_list':emp_list}
    return render(request,'emp.html',my_dict)
    
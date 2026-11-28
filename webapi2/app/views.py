from django.shortcuts import render
import json
# Create your views here.

from app.models import Employee
from django.http import JsonResponse

def get_employee(request):
    qs=Employee.object.all()
    employees=[]
    for emp in qs:
        dict1={'empno':emp.empno,'empname':emp.empname,'job':emp.job,'sal':emp.sal}
        employees.append(dict1)
    json_data=json.dumps(employees)
    return JsonResponse(json_data,safe=False)

def get_one_employee(request,empno):
    qs=Employee.objects.filter(empno=empno)
    if qs.count()==0:
        dict1={'msg':'Invalid Employee Number'}
    else:
        dict1={}
        for emp in qs:
            dict1['empno']=emp.empno
            dict1['ename']=emp.ename
            dict1['job']=emp.job
            dict1['sal']=emp.sal

    return JsonResponse(dict1)
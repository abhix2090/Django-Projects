from django.shortcuts import render

# Create your views here.

def home(request):
    response=render(request,"base.html")
    return response

def createhome(request):
    response=render(request,"emp_create_temp.html")
    return response

from empapp.models import Employee

def emp_create(request):
    empno=request.POST.get("empno")
    empname=request.POST.get("empname")
    job=request.POST.get("job")
    sal=request.POST.get("sal")
    Employee.objects.create(empno=empno,empname=empname,job=job,sal=sal)
    response=render(request,"base.html",context={'msg':"Employee created Successfully"})
    return response

def emp_list(request):
    qs=Employee.objects.all()
    response=render(request,"emp_list_temp.html",context={'qs':qs})
    return response

def emp_edit(request,empno):
    oi=Employee.objects.get(empno=empno)
    response=render(request,"emp_edit_temp.html",context={'oi':oi})
    return response

def emp_update(request):
    empno=request.POST.get("empno")
    empname=request.POST.get("empname")
    job=request.POST.get("job")
    sal=request.POST.get("sal")
    Employee.objects.filter(empno=empno).update(empno=empno,empname=empname,job=job,sal=sal)
    response=render(request,"base.html",context={'msg':"update details successfully"})
    return response

def emp_delete(request,empno):
    qs=Employee.objects.get(empno=empno).delete()
    response=render(request,"base.html",context={'msg':"employee Deleted Successfully"})
    return response
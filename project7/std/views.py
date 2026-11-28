from django.shortcuts import render
from std.models import Student
from std.models import Employee

# Create your views here.
def home(request):
    response=render(request,"hello.html")
    return response

def insert(request):
    rno=request.POST.get("rno")
    name=request.POST.get("sname")
    cls=request.POST.get("cls")
    s=Student(rollno=rno,name=name,cls=cls)            # from std.models import Student
    s.save()
    response=render(request,"hello.html",context={'msg':"Saved"})
    return response
def showresult(request):
    rno = int(request.GET.get("rno"))

    try:
        stud = Student.objects.get(rollno=rno)
        response = render(request,"studresult.html",context={'rno': stud.rollno,'name': stud.name,'cls': stud.cls})
        return response

    except Student.DoesNotExist:
        response = render(request,"searchstud.html",context={'msg': 'Invalid Roll Number'})
        return response

def studhome(request):
    response=render(request,"searchstud.html")
    return response

def findall(request):
    qs=Student.objects.all()
    stud=[]
    for s in qs:
        rno=s.rollno
        name=s.name
        cls=s.cls
        stud.append({
            'rno':rno,
            'name':name,
            'cls':cls
        })
    response=render(request,"findall.html", context={'stud':stud})
    return response
    
def findemployee(request):
    job=request.GET.get("job")
    qs=Employee.objects.filter(job=job)
    response=render(request,"empjobs.html",context={'qs':qs})
    return response

def findemphome(request):
    response=render(request,"empjobs.html")
    return response





from django.shortcuts import render
from app.forms import Studentform
from app.models import Student

# Create your views here.

def add_student(request):
    msg = ""

    if request.method == "POST":
        form = Studentform(request.POST)

        if form.is_valid():
            form.save()
            msg = "Student Created"

        else:
            return render(request, "Stud_tp.html", context={'form': form})

    form = Studentform()
    return render(request, "Stud_tp.html", context={'form': form, 'msg': msg})


def find_result(request):
    rollno = request.GET.get("rollno")

    try:
        stud = Student.objects.get(rollno=int(rollno))

        total = stud.get_total()
        avg = stud.get_avg()
        result = stud.find_result()

        return render(
            request,
            "findresult_tp.html",
            context={
                'stud': stud,
                'total': total,
                'avg': avg,
                'result': result
            }
        )

    except Student.DoesNotExist:
        return render(
            request,
            "findresult_tp.html",
            context={'msg': "Invalid Roll Number"}
        )


def findresult_temp(request):
    return render(request, "findresult_tp.html")
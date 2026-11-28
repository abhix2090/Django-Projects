from django.shortcuts import render
from django.http import HttpResponse
from json import dumps
# Create your views here.

def view1(request):
    stud={'rollno':1,'name':'Sam','course':'python'}
    output=f'''<html><body>
    <p>Student RollNo : {stud['rollno']}<br>
    Student Name : {stud['name']}<br>
    Student Course : {stud['course']}</p>
    </body></html>'''
    return HttpResponse(output)

def view2(request):
    stud={'rollno':1,'name':'Sam','course':'python'}
    stud_json=dumps(stud)
    return HttpResponse(stud_json, content_type="application/json")

from django.http import JsonResponse

def view3(request):
    stud={'rollno':1,'name':'Sam','course':'python'}
    return JsonResponse(stud)

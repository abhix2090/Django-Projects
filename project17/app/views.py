from django.shortcuts import render
from django.views import View
from django.views.generic import TemplateView
from django.http import HttpResponse

# Create your views here.

class FirstView(View):
    def get(self,request):
        output="<h2>This is get Request</h2>"
        response=HttpResponse(output)
        return response
    
    def post(self,request):
        output="<h2>This is post Request</h2>"
        response=HttpResponse(output)
        return response
    
class Display(TemplateView):
    template_name="ft.html"
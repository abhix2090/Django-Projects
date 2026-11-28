from django.shortcuts import render
from app.forms import UserregisterForm
from django.views import View
from django.views.generic import TemplateView
from app.models import Userregister
from django.http import HttpResponse

# Create your views here.
class Registerview(View):
    def get(self,request):
        form=UserregisterForm()
        response=render(request,"register.html",context={'form':form})
        return response
    def post(self,request):
        form=UserregisterForm(request.POST)
        if form.is_valid():
            form.save()
            msg="User Created"
            form=UserregisterForm()
            response=render(request,"register.html",context={'msg':msg})
            return response
        response=render(request,"register.html",context={'form':form})
        return response
    
class Login_home(TemplateView):
    template_name="login.html"

class Login(View):
    def get(self,request):
        try:
            Userregister.objects.get(uname=request.GET.get('uname'),password=request.GET.get('pwd'))
            output="<h2>Login</h2>"
            response=HttpResponse(output)
            return response
        except:
            msg="Inavalid Detail"
            response=render(request,"login.html",context={'msg':msg})
            return response

class Submit(TemplateView):
    template_name="submit.html"
    def get_context_data(self):
        context=super().get_context_data()
        context['name']="SAM"
        context['age']="20"
        return context
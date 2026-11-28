"""
URL configuration for project7 project.

The `urlpatterns` list routes URLs to views. For more information please see:
    https://docs.djangoproject.com/en/6.0/topics/http/urls/
Examples:
Function views
    1. Add an import:  from my_app import views
    2. Add a URL to urlpatterns:  path('', views.home, name='home')
Class-based views
    1. Add an import:  from other_app.views import Home
    2. Add a URL to urlpatterns:  path('', Home.as_view(), name='home')
Including another URLconf
    1. Import the include() function: from django.urls import include, path
    2. Add a URL to urlpatterns:  path('blog/', include('blog.urls'))
"""
from django.contrib import admin
from django.urls import path
from std.views import home
from std.views import insert
from std.views import studhome,showresult
from std.views import findall
from std.views import findemployee
from std.views import findemphome

urlpatterns = [
    path('admin/', admin.site.urls),
    path('home/',home),
    path('insert_student/',insert),
    path('stud/',studhome),
    path('findresult/',showresult),
    path('fall/',findall),
    path('findjob',findemployee),
    path('emphome',findemphome)
]

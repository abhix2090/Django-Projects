"""
URL configuration for project9 project.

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
from empapp.views import home
from empapp.views import createhome,emp_create
from empapp.views import emp_list
from empapp.views import emp_edit,emp_update,emp_delete

urlpatterns = [
    path('admin/', admin.site.urls),
    path('',home),
    path('emp_create/',createhome),
    path('emp_data/',emp_create),
    path('emp_list/',emp_list),
    path('emp_edit/<int:empno>/',emp_edit),
    path('emp_update/',emp_update),
    path('emp_delete/<int:empno>/',emp_delete)
]

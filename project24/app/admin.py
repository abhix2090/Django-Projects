from django.contrib import admin
from .models import Users, Emails
# Register your models here.

admin.site.register([Users, Emails])

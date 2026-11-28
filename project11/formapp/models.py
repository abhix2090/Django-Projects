from django.db import models

# Create your models here.

class usersreg(models.Model):
    name=models.CharField(max_length=20)
    uname=models.CharField(max_length=20,primary_key=True)
    password=models.CharField(max_length=20)
    class Meta:
        db_table="formapp02"

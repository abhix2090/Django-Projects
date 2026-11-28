from django.db import models

# Create your models here.

class Student(models.Model):
    rollno=models.IntegerField(primary_key=True)
    name=models.CharField(max_length=20)
    cls=models.IntegerField()
    class Meta:
        db_table="stud"

class Employee(models.Model):
    empno=models.IntegerField(primary_key=True)
    empname=models.CharField(max_length=20)
    job=models.CharField(max_length=20)
    sal=models.FloatField()
    class Meta:
        db_table="emp"

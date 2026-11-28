from django.db import models

# Create your models here.

class Student(models.Model):
    rollno=models.IntegerField(primary_key=True)
    name=models.CharField(max_length=20)
    
class Marks(models.Model):
    rollno=models.IntegerField()
    sub1=models.FloatField()
    sub2=models.FloatField()
    class Meta:
        db_table="marks"

class Books(models.Model):
    bookid=models.IntegerField(primary_key=True)
    bname=models.CharField(max_length=20)
    class Meta:
        db_table="books"


from django.db import models

# Create your models here.

class Student(models.Model):
    rollno = models.IntegerField(primary_key=True)
    name = models.CharField(max_length=20)
    sub1 = models.IntegerField()
    sub2 = models.IntegerField()

    def find_result(self):
        if self.sub1 >= 40 and self.sub2 >= 40:
            return "Pass"
        else:
            return "Fail"

    def get_total(self):
        return self.sub1 + self.sub2

    def get_avg(self):
        return (self.sub1 + self.sub2) // 2
from django.db import models

# Create your models here.

class userregister(models.Model):
    name=models.CharField(max_length=20)
    uname=models.CharField(primary_key=True,max_length=20)
    password=models.CharField(max_length=30)

    class Meta:
        db_table="formapp"
        
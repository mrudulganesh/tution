from django.db import models
from django.contrib.auth.models import AbstractUser
from django.contrib.auth.models import User


# Create your models here.
class CustomUser(AbstractUser):
    user_type = models.CharField(default=1,max_length=200)
    status = models.IntegerField(default=0)

class Teachers(models.Model):
    course = models.CharField(max_length=255,null=True)
    user = models.ForeignKey(CustomUser,on_delete=models.CASCADE,null=True)
    Age = models.IntegerField(null=True)
    Phone_number =  models.CharField(max_length=255,null=True)
    Image = models.ImageField(blank=True,upload_to="images/",null=True)

class Students(models.Model):
    course = models.CharField(max_length=255,null=True)
    user = models.ForeignKey(CustomUser,on_delete=models.CASCADE,null=True)
    Age = models.IntegerField(null=True)
    Phone_number =  models.CharField(max_length=255,null=True)
    Image = models.ImageField(blank=True,upload_to="simages/",null=True)
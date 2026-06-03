from django.db import models
from django.db.models import TextField


class Course(models.Model):
    name=models.CharField(max_length=255,unique=True)

    def __str__(self):
        return self.name


class Student(models.Model):
    name=models.CharField(max_length=255)
    address=models.CharField(max_length=100)
    birth_year=models.DecimalField(max_digits=15,decimal_places=0)
    created=models.DateTimeField(auto_now_add=True)
    course=models.ForeignKey(Course,on_delete=models.SET_NULL,null=True)

    def __str__(self):
        return self.name




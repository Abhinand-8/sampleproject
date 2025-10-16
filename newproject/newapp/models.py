from django.db import models

# Create your models here.

class student(models.Model):
    name=models.CharField(max_length=10)
    age=models.IntegerField()
class car(models.Model):
    brand=models.CharField(max_length=15)
    model=models.CharField(max_length=15)
    year=models.IntegerField()
    pic=models.FileField(upload_to='media')

class image(models.Model):
    photo=models.FileField(upload_to='media')
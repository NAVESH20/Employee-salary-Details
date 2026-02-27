from django.db import models

# Create your models here.

class employee(models.Model):
    name=models.CharField(max_length=255)
    ex=models.IntegerField()
    salary=models.DecimalField(max_digits=5,decimal_places = 2)
    bonus=models.DecimalField(max_digits=5,decimal_places = 2)

class pro(models.Model):
    name=models.CharField(max_length=255)
    ex=models.IntegerField()
    salary=models.DecimalField(max_digits=5,decimal_places = 2)
    image=models.ImageField(upload_to="image/")
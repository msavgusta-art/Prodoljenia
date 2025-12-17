from django.db import models
from django.contrib.auth.models import User

class University(models.Model):
    name = models.CharField(max_length=255)
    addres = models.CharField(max_length=255)
    phone = models.CharField(max_length=12)
    working_hours = models.DateTimeField(default=12:00,18:00)
    post = models.ForeignKey(post, on_delete=models.CASCADE)

    def __str__(self):
        return self.name
    
class Faculty(models.Model):
    name = models.CharField(max_length=255)
    description = models.TextField()
    subject = models.ForeignKey(name, related_name='course')

    def __str__(self):
        return self.name

class Сourse(models.Model):
    name = models.CharField(max_length=255)
    elder = models.CharField(max_length=30)
    subject = models.ForeignKey(name, related_name='course')

    def __str__(self):
        return self.name
    
class Group(models.Model):
    name = models.CharField(max_length=255)
    student_id = models.ForeignKey(University,on_delete=models.CASCADE)
    course = models.ForeignKey(Сourse, related_name='group')

    def __str__(self):
        return self.name 
    
class student(models.Model):
    name = models.CharField(max_length=255)
    surname = models.CharField(max_length=255)
    course = models.ForeignKey(Сourse, related_name='student')
    group = models.ForeignKey(Сourse, related_name='student')

    def __str__(self):
        return self.name
    
class Items(models.Model):
    name = models.CharField
    start_date = models.DateField()
    end_date = models.DateField()

    def __str__(self):
        return self.name


class Ratings(models.Model):
    name = models.IntegerField()

    def __str__(self):
        return self.name












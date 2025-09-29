from django.db import models
from django.contrib.auth.models import User

class Course(models.Model):
    course_name = models.CharField(max_length=255)
    fee = models.IntegerField()
    def __str__(self):
        return self.course_name

class Student(models.Model):
    course = models.ForeignKey(Course, on_delete=models.CASCADE, null=True)
    student_name = models.CharField(max_length=255)
    student_address = models.CharField(max_length=255)
    student_age = models.IntegerField(null=True, blank=True)
    joining_date = models.DateField()
    def __str__(self):
        return self.student_name

class Teacher(models.Model):
    user = models.ForeignKey(User, on_delete=models.CASCADE, null=True)
    course = models.ForeignKey(Course, on_delete=models.CASCADE, null=True)
    address = models.CharField(max_length=255)
    age = models.IntegerField(null=True, blank=True)
    contact = models.CharField(max_length=255)
    img = models.ImageField(blank=True, upload_to="image/", null=True)
    def __str__(self):
        return self.user.username if self.user else "No User"
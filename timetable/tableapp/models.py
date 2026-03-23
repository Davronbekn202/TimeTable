from django.db import models
from django.db.models import ForeignKey, CASCADE
from django.db.models.fields import IntegerField, CharField, DateTimeField


# Create your models here.

class Course(models.Model):
    course_name = CharField(max_length=100)
    def __str__(self):
        return self.course_name

class BaseModel(models.Model):
    name = CharField(max_length=300)
    auditory = CharField(max_length=200)
    group_name = CharField(max_length=100)
    course = ForeignKey(Course, on_delete=CASCADE, null=True, blank=True)
    start = DateTimeField()
    end = DateTimeField()

    def __str__(self):
        return self.name


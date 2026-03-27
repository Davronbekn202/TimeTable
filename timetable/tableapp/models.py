from django.db import models
from django.db.models import ForeignKey, CASCADE, PROTECT
from django.db.models.fields import CharField, DateTimeField


from django.db import models


class Course(models.Model):
    course_name = CharField(max_length=100)

    def __str__(self):
        return self.course_name


class Group(models.Model):
    group_name = CharField(max_length=100)
    course = models.ForeignKey(Course, on_delete=PROTECT, related_name='groups')

    def __str__(self):
        return self.group_name


class Student(models.Model):
    name = CharField(max_length=300)
    auditory = CharField(max_length=200)
    group = ForeignKey(Group, on_delete=PROTECT, related_name='students')

    def __str__(self):
        return self.name


class Teacher(models.Model):
    name = CharField(max_length=100)
    groups = models.ManyToManyField(Group, related_name='teachers')

    def __str__(self):
        return self.name


class Staff(models.Model):

    ROLE_CHOICES = [
        ('admin', 'Administrator'),
        ('manager', 'Manager'),
        ('reception', 'Reception'),
        ('accountant', 'Accountant'),
    ]

    full_name = CharField(max_length=150)
    role = CharField(max_length=50, choices=ROLE_CHOICES)
    phone = CharField(max_length=20)
    email = models.EmailField(unique=True)
    hired_date = models.DateField(auto_now_add=True)

    def __str__(self):
        return f"{self.full_name} ({self.role})"


class Attendance(models.Model):
    student = ForeignKey(Student, on_delete=CASCADE, related_name='attendances')
    date = models.DateField()
    start = DateTimeField()
    end = DateTimeField()
    is_present = models.BooleanField(default=True)

    marked_by = ForeignKey(Staff, on_delete=models.SET_NULL, null=True, blank=True)

    def __str__(self):
        return f"{self.student.name} - {self.date}"

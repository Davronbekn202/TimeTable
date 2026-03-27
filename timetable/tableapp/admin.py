from django.contrib import admin
from .models import Course,Group,Staff,Student,Teacher,Attendance

# Register your models here.
admin.site.register(Course)
admin.site.register(Group)
admin.site.register(Staff)
admin.site.register(Student)
admin.site.register(Teacher)
admin.site.register(Attendance)


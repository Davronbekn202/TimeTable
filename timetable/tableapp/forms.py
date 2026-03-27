from django import forms
from .models import Student, Group, Course, Staff, Attendance,Teacher


class StudentForm(forms.ModelForm):
    class Meta:
        model = Student
        fields = "__all__"


class GroupForm(forms.ModelForm):
    class Meta:
        model = Group
        fields = "__all__"


class CourseForm(forms.ModelForm):
    class Meta:
        model = Course
        fields = "__all__"


class StaffForm(forms.ModelForm):
    class Meta:
        model = Staff
        fields = "__all__"


class AttendanceForm(forms.ModelForm):
    class Meta:
        model = Attendance
        fields = "__all__"

class TeacherForm(forms.ModelForm):
    class Meta:
        model = Teacher
        fields = '__all__'
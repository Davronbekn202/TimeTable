from datetime import datetime
from django.shortcuts import render, redirect, get_object_or_404
from .models import Student, Group, Course, Staff, Attendance,Teacher
from .forms import StudentForm, GroupForm, CourseForm, StaffForm, AttendanceForm,TeacherForm
from .utils import Calendar


def home(request):
    context = {
        "courses": Course.objects.count(),
        "students": Student.objects.count(),
        "groups": Group.objects.count(),
        "staff": Staff.objects.count(),
    }
    return render(request, "core/dashboard.html", context)



def student_list(request):
    students = Student.objects.all()
    return render(request, 'core/student/list.html', {'data': students})


def student_create(request):
    form = StudentForm(request.POST or None)
    if form.is_valid():
        form.save()
        return redirect('student_list')
    return render(request, 'core/student/form.html', {'form': form})


def student_update(request, pk):
    student = get_object_or_404(Student, pk=pk)
    form = StudentForm(request.POST or None, instance=student)
    if form.is_valid():
        form.save()
        return redirect('student_list')
    return render(request, 'core/student/form.html', {'form': form})


def student_delete(request, pk):
    student = get_object_or_404(Student, pk=pk)
    student.delete()
    return redirect('student_list')


def student_detail(request, pk):
    student = get_object_or_404(Student, pk=pk)
    return render(request, 'core/student/detail.html', {'item': student})



def group_list(request):
    groups = Group.objects.all()
    return render(request, 'core/group/list.html', {'data': groups})


def group_create(request):
    form = GroupForm(request.POST or None)
    if form.is_valid():
        form.save()
        return redirect('group_list')
    return render(request, 'core/group/form.html', {'form': form})


def group_update(request, pk):
    group = get_object_or_404(Group, pk=pk)
    form = GroupForm(request.POST or None, instance=group)
    if form.is_valid():
        form.save()
        return redirect('group_list')
    return render(request, 'core/group/form.html', {'form': form})


def group_delete(request, pk):
    group = get_object_or_404(Group, pk=pk)
    group.delete()
    return redirect('group_list')


def group_detail(request, pk):
    group = get_object_or_404(Group, pk=pk)
    return render(request, 'core/group/detail.html', {'item': group})



def staff_list(request):
    staff = Staff.objects.all()
    return render(request, 'core/staff/list.html', {'data': staff})


def staff_create(request):
    form = StaffForm(request.POST or None)
    if form.is_valid():
        form.save()
        return redirect('staff_list')
    return render(request, 'core/staff/form.html', {'form': form})


def staff_detail(request, pk):
    staff = get_object_or_404(Staff, pk=pk)
    return render(request, 'core/staff/detail.html', {'item': staff})



def attendance_list(request):
    attendance = Attendance.objects.all()
    return render(request, 'core/attendance/list.html', {'data': attendance})


def attendance_create(request):
    form = AttendanceForm(request.POST or None)
    if form.is_valid():
        form.save()
        return redirect('attendance_list')
    return render(request, 'core/attendance/form.html', {'form': form})


def attendance_detail(request, pk):
    attendance = get_object_or_404(Attendance, pk=pk)
    return render(request, 'core/attendance/detail.html', {'item': attendance})



def course_list(request):
    courses = Course.objects.all()
    return render(request, 'core/course/course_list.html', {'courses': courses})


def course_create(request):
    form = CourseForm(request.POST or None)
    if form.is_valid():
        form.save()
        return redirect('course_list')
    return render(request, 'core/course/course_form.html', {'form': form})


def course_update(request, pk):
    course = get_object_or_404(Course, pk=pk)
    form = CourseForm(request.POST or None, instance=course)
    if form.is_valid():
        form.save()
        return redirect('course_list')
    return render(request, 'core/course/course_form.html', {'form': form})


def course_delete(request, pk):
    course = get_object_or_404(Course, pk=pk)
    if request.method == "POST":
        course.delete()
        return redirect('course_list')
    return render(request, 'core/course/course_confirm_delete.html', {'course': course})


def course_detail(request, pk):
    course = get_object_or_404(Course, pk=pk)
    return render(request, 'core/course/course_detail.html', {'course': course})



def calendar_view(request, pk):
    course = get_object_or_404(Course, pk=pk)

    now = datetime.now()
    year = now.year

    months = []
    for month in range(1, 13):
        cal = Calendar(year, month, course)
        months.append(cal.formatmonth(withyear=True))

    return render(request, 'core/calendar.html', {
        'months': months,
        'year': year,
        'course': course
    })

def teacher_list(request):
    data = Teacher.objects.all()
    return render(request, 'core/teacher/list.html', {'data': data})


def teacher_create(request):
    if request.method == 'POST':
        form = TeacherForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect('teacher_list')
    else:
        form = TeacherForm()

    return render(request, 'core/teacher/form.html', {'form': form})

def teacher_update(request, pk):
    teacher = get_object_or_404(Teacher, pk=pk)

    if request.method == 'POST':
        form = TeacherForm(request.POST, instance=teacher)
        if form.is_valid():
            form.save()
            return redirect('teacher_list')
    else:
        form = TeacherForm(instance=teacher)

    return render(request, 'core/teacher/form.html', {'form': form})

def teacher_delete(request, pk):
    teacher = get_object_or_404(Teacher, pk=pk)

    if request.method == 'POST':
        teacher.delete()
        return redirect('teacher_list')

    return render(request, 'core/teacher/confirm_delete.html', {'item': teacher})

def teacher_detail(request, pk):
    teacher = get_object_or_404(Teacher, pk=pk)
    return render(request, 'core/teacher/detail.html', {'item': teacher})

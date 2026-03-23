from datetime import datetime
from django.shortcuts import render, redirect, get_object_or_404
from .models import BaseModel, Course
from .forms import BaseForm
from .utils import Calendar
# Create your views here.

def home(request):
    information = BaseModel.objects.all()
    information2 = Course.objects.all()
    contex = {
        'forms': information,
        'course':information2
        }
    return render(request, 'home.html', contex)


def create(request):
    if request.method == 'POST':
        form = BaseForm(request.POST, request.FILES)
        if form.is_valid():
            form.save()
            return redirect('home-page')
    else:
        form = BaseForm()
    return render(request, 'crud/create.html', {'form': form})


def update(request, pk):
    post = get_object_or_404(BaseModel, pk=pk)
    if request.method == 'POST':
        form = BaseForm(request.POST, instance=post)
        if form.is_valid():
            form.save()
            return redirect('home-page')
    else:
        form = BaseForm(instance=post)
    return render(request, 'crud/create.html', {'form': form})


def delete(request, pk):
    info = get_object_or_404(BaseModel, pk=pk)
    info.delete()
    return redirect('home-page')

def details(request, pk):
    course = get_object_or_404(Course, pk=pk)
    info = get_object_or_404(BaseModel, pk=pk)
    return render(request, 'crud/details.html', {'info': info, 'course':course})

def calendar_view(request, pk):
    course = get_object_or_404(Course, pk=pk)

    now = datetime.now()
    year = now.year

    months = []
    for month in range(1, 13):
        cal = Calendar(year, month, course)
        months.append(cal.formatmonth(withyear=True))

    return render(request, 'calendar.html', {
        'months': months,
        'year': year,
        'course': course
    })


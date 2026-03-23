from django.urls import path
from . import views

urlpatterns = [
    path('',views.home,name='home-page'),
    path('create/',views.create ,name='create'),
    path('update/<int:pk>/',views.update ,name='update'),
    path('delete/<int:pk>/',views.delete ,name='delete'),
    path('detail/<int:pk>/', views.details, name='detail'),
    path('calendar/<int:pk>/', views.calendar_view, name='calendar')
]
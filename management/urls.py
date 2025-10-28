from django.urls import path
from . import views

app_name = 'management'

urlpatterns = [
    path('', views.dashboard, name='dashboard'),
    path('students/', views.student_list, name='student_list'),
    path('faculty/', views.faculty_list, name='faculty_list'),
    path('courses/', views.course_list, name='course_list'),
    path('departments/', views.department_list, name='department_list'),
]

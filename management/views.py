from django.shortcuts import render
from django.db.models import Count
from .models import Department, Course, Faculty, Student, ClassSection, Attendance, Grade


def dashboard(request):
    context = {
        'total_students': Student.objects.count(),
        'total_faculty': Faculty.objects.count(),
        'total_courses': Course.objects.count(),
        'total_departments': Department.objects.count(),
        'recent_students': Student.objects.all()[:5],
        'recent_faculty': Faculty.objects.all()[:5],
        'departments': Department.objects.annotate(
            student_count=Count('students'),
            faculty_count=Count('faculty')
        ),
    }
    return render(request, 'management/dashboard.html', context)


def student_list(request):
    students = Student.objects.select_related('department').all()
    return render(request, 'management/student_list.html', {'students': students})


def faculty_list(request):
    faculty = Faculty.objects.select_related('department').all()
    return render(request, 'management/faculty_list.html', {'faculty': faculty})


def course_list(request):
    courses = Course.objects.select_related('department').all()
    return render(request, 'management/course_list.html', {'courses': courses})


def department_list(request):
    departments = Department.objects.annotate(
        student_count=Count('students'),
        faculty_count=Count('faculty'),
        course_count=Count('courses')
    )
    return render(request, 'management/department_list.html', {'departments': departments})

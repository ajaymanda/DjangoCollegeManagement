from django.contrib import admin
from .models import Department, Course, Faculty, Student, ClassSection, Attendance, Grade


@admin.register(Department)
class DepartmentAdmin(admin.ModelAdmin):
    list_display = ['code', 'name', 'head_of_department', 'established_date']
    search_fields = ['name', 'code']
    list_filter = ['established_date']


@admin.register(Course)
class CourseAdmin(admin.ModelAdmin):
    list_display = ['code', 'name', 'department', 'semester', 'credits']
    search_fields = ['code', 'name']
    list_filter = ['department', 'semester', 'credits']
    ordering = ['semester', 'code']


@admin.register(Faculty)
class FacultyAdmin(admin.ModelAdmin):
    list_display = ['employee_id', 'get_full_name', 'department', 'designation', 'email']
    search_fields = ['employee_id', 'first_name', 'last_name', 'email']
    list_filter = ['department', 'designation', 'date_of_joining']
    ordering = ['first_name', 'last_name']


@admin.register(Student)
class StudentAdmin(admin.ModelAdmin):
    list_display = ['roll_number', 'get_full_name', 'department', 'year', 'email']
    search_fields = ['roll_number', 'first_name', 'last_name', 'email']
    list_filter = ['department', 'year', 'date_of_admission']
    ordering = ['roll_number']


@admin.register(ClassSection)
class ClassSectionAdmin(admin.ModelAdmin):
    list_display = ['course', 'section_name', 'faculty', 'academic_year', 'student_count', 'max_students']
    search_fields = ['course__code', 'course__name', 'section_name']
    list_filter = ['academic_year', 'course__department']
    filter_horizontal = ['students']


@admin.register(Attendance)
class AttendanceAdmin(admin.ModelAdmin):
    list_display = ['student', 'class_section', 'date', 'status']
    search_fields = ['student__roll_number', 'student__first_name', 'student__last_name']
    list_filter = ['status', 'date', 'class_section']
    date_hierarchy = 'date'
    ordering = ['-date']


@admin.register(Grade)
class GradeAdmin(admin.ModelAdmin):
    list_display = ['student', 'class_section', 'exam_type', 'marks_obtained', 'total_marks', 'grade', 'exam_date']
    search_fields = ['student__roll_number', 'student__first_name', 'student__last_name', 'exam_type']
    list_filter = ['grade', 'exam_type', 'exam_date', 'class_section__course']
    date_hierarchy = 'exam_date'
    ordering = ['-exam_date']

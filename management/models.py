from django.db import models
from django.core.validators import MinValueValidator, MaxValueValidator


class Department(models.Model):
    name = models.CharField(max_length=100, unique=True)
    code = models.CharField(max_length=10, unique=True)
    description = models.TextField(blank=True)
    head_of_department = models.CharField(max_length=100, blank=True)
    established_date = models.DateField(null=True, blank=True)
    
    class Meta:
        ordering = ['name']
    
    def __str__(self):
        return f"{self.name} ({self.code})"


class Course(models.Model):
    SEMESTER_CHOICES = [
        (1, 'Semester 1'),
        (2, 'Semester 2'),
        (3, 'Semester 3'),
        (4, 'Semester 4'),
        (5, 'Semester 5'),
        (6, 'Semester 6'),
        (7, 'Semester 7'),
        (8, 'Semester 8'),
    ]
    
    name = models.CharField(max_length=200)
    code = models.CharField(max_length=20, unique=True)
    department = models.ForeignKey(Department, on_delete=models.CASCADE, related_name='courses')
    credits = models.IntegerField(validators=[MinValueValidator(1), MaxValueValidator(10)])
    semester = models.IntegerField(choices=SEMESTER_CHOICES)
    description = models.TextField(blank=True)
    
    class Meta:
        ordering = ['semester', 'code']
    
    def __str__(self):
        return f"{self.code} - {self.name}"


class Faculty(models.Model):
    DESIGNATION_CHOICES = [
        ('PROF', 'Professor'),
        ('ASSOC_PROF', 'Associate Professor'),
        ('ASST_PROF', 'Assistant Professor'),
        ('LECTURER', 'Lecturer'),
        ('LAB_ASST', 'Lab Assistant'),
    ]
    
    employee_id = models.CharField(max_length=20, unique=True)
    first_name = models.CharField(max_length=50)
    last_name = models.CharField(max_length=50)
    email = models.EmailField(unique=True)
    phone = models.CharField(max_length=15)
    department = models.ForeignKey(Department, on_delete=models.CASCADE, related_name='faculty')
    designation = models.CharField(max_length=20, choices=DESIGNATION_CHOICES)
    date_of_joining = models.DateField()
    qualification = models.CharField(max_length=100)
    address = models.TextField()
    
    class Meta:
        ordering = ['first_name', 'last_name']
        verbose_name_plural = 'Faculty'
    
    def __str__(self):
        return f"{self.first_name} {self.last_name} - {self.employee_id}"
    
    def get_full_name(self):
        return f"{self.first_name} {self.last_name}"


class Student(models.Model):
    YEAR_CHOICES = [
        (1, 'First Year'),
        (2, 'Second Year'),
        (3, 'Third Year'),
        (4, 'Fourth Year'),
    ]
    
    roll_number = models.CharField(max_length=20, unique=True)
    first_name = models.CharField(max_length=50)
    last_name = models.CharField(max_length=50)
    email = models.EmailField(unique=True)
    phone = models.CharField(max_length=15)
    department = models.ForeignKey(Department, on_delete=models.CASCADE, related_name='students')
    year = models.IntegerField(choices=YEAR_CHOICES)
    date_of_birth = models.DateField()
    date_of_admission = models.DateField()
    address = models.TextField()
    guardian_name = models.CharField(max_length=100)
    guardian_phone = models.CharField(max_length=15)
    
    class Meta:
        ordering = ['roll_number']
    
    def __str__(self):
        return f"{self.roll_number} - {self.first_name} {self.last_name}"
    
    def get_full_name(self):
        return f"{self.first_name} {self.last_name}"


class ClassSection(models.Model):
    course = models.ForeignKey(Course, on_delete=models.CASCADE, related_name='sections')
    section_name = models.CharField(max_length=10)
    faculty = models.ForeignKey(Faculty, on_delete=models.SET_NULL, null=True, related_name='teaching_sections')
    academic_year = models.CharField(max_length=9)
    students = models.ManyToManyField(Student, related_name='enrolled_sections', blank=True)
    max_students = models.IntegerField(default=60)
    
    class Meta:
        ordering = ['course', 'section_name']
        unique_together = ['course', 'section_name', 'academic_year']
    
    def __str__(self):
        return f"{self.course.code} - Section {self.section_name} ({self.academic_year})"
    
    def student_count(self):
        return self.students.count()


class Attendance(models.Model):
    STATUS_CHOICES = [
        ('P', 'Present'),
        ('A', 'Absent'),
        ('L', 'Late'),
        ('E', 'Excused'),
    ]
    
    student = models.ForeignKey(Student, on_delete=models.CASCADE, related_name='attendance_records')
    class_section = models.ForeignKey(ClassSection, on_delete=models.CASCADE, related_name='attendance_records')
    date = models.DateField()
    status = models.CharField(max_length=1, choices=STATUS_CHOICES, default='P')
    remarks = models.CharField(max_length=200, blank=True)
    
    class Meta:
        ordering = ['-date', 'student']
        unique_together = ['student', 'class_section', 'date']
    
    def __str__(self):
        return f"{self.student.roll_number} - {self.class_section} - {self.date} ({self.get_status_display()})"


class Grade(models.Model):
    GRADE_CHOICES = [
        ('A+', 'A+ (Outstanding)'),
        ('A', 'A (Excellent)'),
        ('B+', 'B+ (Very Good)'),
        ('B', 'B (Good)'),
        ('C+', 'C+ (Average)'),
        ('C', 'C (Below Average)'),
        ('D', 'D (Pass)'),
        ('F', 'F (Fail)'),
    ]
    
    student = models.ForeignKey(Student, on_delete=models.CASCADE, related_name='grades')
    class_section = models.ForeignKey(ClassSection, on_delete=models.CASCADE, related_name='grades')
    exam_type = models.CharField(max_length=50)
    marks_obtained = models.DecimalField(max_digits=5, decimal_places=2, validators=[MinValueValidator(0)])
    total_marks = models.DecimalField(max_digits=5, decimal_places=2, validators=[MinValueValidator(0)])
    grade = models.CharField(max_length=2, choices=GRADE_CHOICES)
    exam_date = models.DateField()
    remarks = models.TextField(blank=True)
    
    class Meta:
        ordering = ['-exam_date', 'student']
    
    def __str__(self):
        return f"{self.student.roll_number} - {self.class_section.course.code} - {self.exam_type}"
    
    def percentage(self):
        if self.total_marks > 0:
            return (self.marks_obtained / self.total_marks) * 100
        return 0

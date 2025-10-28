# College Management System

## Overview
A comprehensive Django-based college management system for managing students, faculty, courses, departments, attendance, and grades. The system provides a clean, modern web interface with Bootstrap 5 styling and a powerful Django admin panel for data management.

**Current State:** Fully functional MVP with all core modules implemented and running successfully.

## Recent Changes
**October 28, 2025:**
- Initial project setup with Django 5.2.7
- Created PostgreSQL database integration
- Implemented all core models (Department, Student, Faculty, Course, ClassSection, Attendance, Grade)
- Set up Django admin interface with custom configurations
- Created dashboard and list views for all entities
- Designed responsive UI with Bootstrap 5 and gradient color scheme
- Configured workflow to run Django server on port 5000

## Project Architecture

### Technology Stack
- **Backend:** Django 5.2.7 (Python 3.11)
- **Database:** PostgreSQL (via Replit integration)
- **Frontend:** Django Templates, Bootstrap 5, Bootstrap Icons
- **Package Manager:** uv

### Project Structure
```
college_system/          # Django project configuration
  ├── settings.py        # Project settings with PostgreSQL config
  ├── urls.py            # Main URL routing
  └── wsgi.py            # WSGI configuration

management/              # Main application
  ├── models.py          # Database models (7 models)
  ├── admin.py           # Admin interface configuration
  ├── views.py           # View functions for dashboard and lists
  ├── urls.py            # URL routing for management app
  └── templates/
      └── management/
          ├── base.html              # Base template with navbar
          ├── dashboard.html         # Main dashboard
          ├── student_list.html      # Student listing
          ├── faculty_list.html      # Faculty listing
          ├── course_list.html       # Course listing
          └── department_list.html   # Department listing

manage.py                # Django management script
```

### Database Models

1. **Department:** Represents academic departments
   - Fields: name, code, description, head_of_department, established_date
   - Relationships: One-to-many with Students, Faculty, Courses

2. **Student:** Stores student information
   - Fields: roll_number, name, email, phone, year, dates, address, guardian info
   - Relationships: Many-to-one with Department, Many-to-many with ClassSection

3. **Faculty:** Faculty/staff information
   - Fields: employee_id, name, email, designation, qualification, etc.
   - Relationships: Many-to-one with Department, One-to-many with ClassSection

4. **Course:** Academic courses
   - Fields: code, name, credits, semester, description
   - Relationships: Many-to-one with Department

5. **ClassSection:** Class sections with student enrollments
   - Fields: section_name, academic_year, max_students
   - Relationships: Many-to-one with Course and Faculty, Many-to-many with Student

6. **Attendance:** Student attendance tracking
   - Fields: date, status (Present/Absent/Late/Excused), remarks
   - Relationships: Many-to-one with Student and ClassSection

7. **Grade:** Student grades and exam results
   - Fields: exam_type, marks, grade, exam_date, remarks
   - Relationships: Many-to-one with Student and ClassSection

### Features Implemented

✅ **Student Management:** Complete CRUD via admin, listing page
✅ **Faculty Management:** Employee records with department assignment
✅ **Course Management:** Course catalog with semester organization
✅ **Department Management:** Department overview with statistics
✅ **Class Sections:** Course sections with student enrollment
✅ **Attendance System:** Daily attendance tracking with status options
✅ **Grade Management:** Exam results and grade recording
✅ **Admin Dashboard:** Statistics overview with recent records
✅ **Responsive UI:** Modern, gradient-based design with Bootstrap 5

### Workflow Configuration
- **Server:** `python manage.py runserver 0.0.0.0:5000`
  - Runs Django development server on port 5000
  - Auto-reloads on file changes
  - Accessible via Replit webview

### Environment Variables
The following environment variables are automatically configured:
- `DATABASE_URL`: PostgreSQL connection string
- `PGHOST`, `PGPORT`, `PGUSER`, `PGPASSWORD`, `PGDATABASE`: PostgreSQL credentials

### Usage Instructions

**Admin Panel:**
1. Access at `/admin/`
2. Create a superuser: `python manage.py createsuperuser`
3. Manage all data through the admin interface

**Main Dashboard:**
- Access at `/` to view overview statistics
- Navigate to Students, Faculty, Courses, or Departments from the navbar
- All pages feature responsive tables with clean styling

### Next Phase Features
- Student/parent portal for viewing grades and attendance
- Fee management and payment tracking
- Timetable generation system
- Examination scheduling
- Library management module
- Notification system for announcements

## User Preferences
- Modern, professional UI with gradient colors (purple/blue theme)
- Clean, organized code structure
- PostgreSQL for data persistence
- Django admin for data management

# Django College Management System

A comprehensive college management system built with Django for managing students, faculty, courses, departments, attendance, and grades.

## Prerequisites

- Python 3.11 or higher
- PostgreSQL database (local or remote)
- [uv](https://github.com/astral-sh/uv) package manager (recommended) OR use pip/venv

## Quick Start

### 1. Install Dependencies

**Option A: Using uv (recommended)**
```bash
# Install uv if you haven't already
# On Windows:
pip install uv

# Install project dependencies
uv sync
```

**Option B: Using pip**
```bash
# Create a virtual environment
python -m venv venv

# Activate virtual environment
# On Windows:
venv\Scripts\activate

# Install dependencies
pip install -r requirements.txt
```

### 2. Set Up Environment Variables

Create a `.env` file in the project root with your PostgreSQL database credentials:

```env
PGDATABASE=your_database_name
PGUSER=your_database_user
PGPASSWORD=your_database_password
PGHOST=localhost
PGPORT=5432
```

**Note:** If running locally without PostgreSQL:
- You can use SQLite for development by modifying `college_system/settings.py`:
  ```python
  DATABASES = {
      'default': {
          'ENGINE': 'django.db.backends.sqlite3',
          'NAME': BASE_DIR / 'db.sqlite3',
      }
  }
  ```

### 3. Run Database Migrations

```bash
python manage.py migrate
```

### 4. Create a Superuser Account

```bash
python manage.py createsuperuser
```

Follow the prompts to create an admin user.

### 5. Run the Development Server

```bash
python manage.py runserver
```

The application will be available at: http://127.0.0.1:8000/

## Access Points

- **Main Dashboard**: http://127.0.0.1:8000/
- **Admin Panel**: http://127.0.0.1:8000/admin/
- **Students**: http://127.0.0.1:8000/students/
- **Faculty**: http://127.0.0.1:8000/faculty/
- **Courses**: http://127.0.0.1:8000/courses/
- **Departments**: http://127.0.0.1:8000/departments/

## Features

- ✅ Student Management
- ✅ Faculty Management  
- ✅ Course Management
- ✅ Department Management
- ✅ Class Section Management
- ✅ Attendance Tracking
- ✅ Grade Management
- ✅ Django Admin Interface
- ✅ Responsive Dashboard

## Project Structure

```
college_system/          # Django project configuration
management/              # Main application
  ├── models.py          # Database models
  ├── views.py           # View functions
  ├── urls.py            # URL routing
  └── templates/          # HTML templates
```

## Technology Stack

- Django 5.2.7
- PostgreSQL / SQLite
- Bootstrap 5
- Python 3.11+

## Notes

- The project is configured to use PostgreSQL by default. To use SQLite for local development, modify the database settings in `college_system/settings.py`.
- All sensitive data should be stored in the `.env` file (which should be added to `.gitignore`).

"# DjangoCollegeManagement" 

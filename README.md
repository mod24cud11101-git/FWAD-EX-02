## EX-02  ORM Web Application

## AIM

To develop a Django Application to store and retrieve data from a Course Registration Database using ORM.

## DESIGN STEPS

STEP 1:
Clone the problem from GitHub

STEP 2:
Create a new app in Django project

STEP 3:
Enter the code for admin.py and models.py

STEP 4:
Detect changes and create migration files that describe how to modify the database schema

STEP 5:
Execute the migration files and update the database schema to match your Django models

STEP 6:
Create a superuser with full access rights to all models and data through the admin interface.

STEP 7:
Apply the migration files of the created app to the database

STEP 8:
Execute Django admin using localhost and create details for 10 entries

### PROGRAM

**1. models.py**

```python
from django.db import models

class CourseRegistration(models.Model):
    student_name = models.CharField(max_length=100)
    email = models.EmailField()
    course_name = models.CharField(max_length=100)
    registration_date = models.DateField()
    phone_number = models.CharField(max_length=15)

    def __str__(self):
        return self.student_name
```

**2. admin.py**

```python
from django.contrib import admin
from .models import CourseRegistration

admin.site.register(CourseRegistration)
```

**3. views.py**

```python
from django.shortcuts import render, redirect
from .models import CourseRegistration

def course_list(request):
    students = CourseRegistration.objects.all()
    return render(request, 'courses/course_list.html', {
        'students': students
    })

def register_student(request):
    if request.method == 'POST':
        CourseRegistration.objects.create(
            student_name=request.POST['student_name'],
            email=request.POST['email'],
            course_name=request.POST['course_name'],
            registration_date=request.POST['registration_date'],
            phone_number=request.POST['phone_number']
        )
        return redirect('course_list')
    return render(request, 'courses/register.html')
```

**4. courses/urls.py**

```python
from django.urls import path
from . import views

urlpatterns = [
    path('', views.course_list, name='course_list'),
    path('register/', views.register_student, name='register_student'),
]
```

**5. course_project/urls.py**

```python
from django.contrib import admin
from django.urls import path, include

urlpatterns = [
    path('admin/', admin.site.urls),
    path('', include('courses.urls')),
]
```

**6. Database Migration Commands**

```bash
python manage.py makemigrations
python manage.py migrate
```

**7. Create Superuser**

```bash
python manage.py createsuperuser
```

**8. Run the Application**

```bash
python manage.py runserver
```

## OUTPUT:

<img width="1920" height="1080" alt="Screenshot (57)" src="https://github.com/user-attachments/assets/04c56c7e-b1cc-462c-af8b-7aaba49f6b7b" />

<img width="1920" height="1080" alt="Screenshot (58)" src="https://github.com/user-attachments/assets/15caac80-4225-4ee8-9284-bc6f8ee186b6" />


**RESULT:**

Thus, the Django application for creating a Course Registration Database using ORM was successfully developed and executed. The application successfully stores and retrieves student registration details, and 11 records were verified using Django Admin and the web interface.

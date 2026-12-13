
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

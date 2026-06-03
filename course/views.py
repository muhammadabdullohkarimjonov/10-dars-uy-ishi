from django.shortcuts import render, get_object_or_404, redirect
from .models import Course, Student
from .forms import CourseForm, StudentForm

def course_detail(request, id):
    course = get_object_or_404(Course, id=id)

    context = {
        'course': course,
        'students': course.student_set.all()
    }

    return render(request, 'course/course_detail.html', context)

def course_list(request):
    courses = Course.objects.all()
    context = {
        'courses': courses
    }
    return render(request, 'course/all_course_list.html', context)

def student_list(request):
    students = Student.objects.all()
    context = {
        'students': students
    }
    return render(request, 'course/students_list.html', context)

def add_course(request):
    if request.user.is_authenticated:
        if request.method == 'POST':
            form = CourseForm(request.POST)
            if form.is_valid():
                course = form.save()
                return redirect('course_detail', course_id=course.pk)
        else:
            form = CourseForm()

        context = {
            'form': form
        }

        return render(request, 'course/add_course.html', context)

    return redirect('course_list')

def update_course(request, course_id):
    course = get_object_or_404(Course, pk=course_id)

    if request.user.is_authenticated:
        if request.method == 'POST':
            form = CourseForm(request.POST, instance=course)
            if form.is_valid():
                form.save()
                return redirect('course_detail', course_id=course.pk)
        else:
            form = CourseForm(instance=course)

        context = {
            'form': form
        }
        return render(request, 'course/update_course.html', context)

    return redirect('course_list')

def add_student(request):
    if request.user.is_authenticated:
        if request.method == 'POST':
            form = StudentForm(request.POST)
            if form.is_valid():
                student = form.save()
                return redirect('student_detail', student_id=student.pk)
        else:
            form = StudentForm()

        context = {
            'form': form
        }

        return render(request, 'student/add_student.html', context)

    return redirect('course_list')

def update_student(request, student_id):
    student = get_object_or_404(Student, pk=student_id)

    if request.user.is_authenticated:
        if request.method == 'POST':
            form = StudentForm(request.POST, instance=student)
            if form.is_valid():
                form.save()
                return redirect('student_detail', student_id=student.pk)
        else:
            form = StudentForm(instance=student)

        context = {
            'form': form
        }

        return render(request, 'student/update_student.html', context)

    return redirect('course_list')
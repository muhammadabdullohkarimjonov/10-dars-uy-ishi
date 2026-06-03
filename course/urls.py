from django.urls import path

from .views import course_list, student_list, course_detail, add_course, update_course, add_student, update_student

urlpatterns = [
    path('', course_list, name='course_list'),

    path('students/', student_list, name='student_list'),

    path('course/<int:id>/', course_detail, name='course_detail'),

    path('course/add/', add_course, name='add_course'),
    path('course/<int:course_id>/update/', update_course, name='update_course'),

    path('student/add/', add_student, name='add_student'),
    path('student/<int:student_id>/update/', update_student, name='update_student'),
]

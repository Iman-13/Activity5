from django.urls import path
from . import views


urlpatterns = [
    path('students/', views.student_list, name='student_list'),
    path('students/add/', views.add_student, name='add_student'),
    path('students/edit/<int:pk>/', views.edit_student, name='edit_student'),
    path('instructors/add/', views.add_instructor, name='add_instructor'),
    path('instructors/edit/<int:pk>/', views.edit_instructor, name='edit_instructor'),
    path('students/delete/<int:pk>/', views.delete_student, name='delete_student'),  
]
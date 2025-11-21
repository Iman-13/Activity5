from django.urls import path
from . import views

urlpatterns = [
  path('register/', views.register_user, name='register_user'),
  path('', views.login_user, name='login_user'),
  path('logout/', views.logout_user, name='logout_user'),
  path('dashboard/', views.dashboard, name='dashboard'),
  path('profile/', views.profile_view, name='profile'),
  path('profile/edit/', views.edit_profile, name='edit_profile'),
  path('subjects/', views.subjects_view, name='subjects'),
  path('student_tab/', views.student_tab, name='student_tab')
]
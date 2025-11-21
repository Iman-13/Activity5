from django.shortcuts import render, redirect
from django.contrib.auth import authenticate, login, logout
from django.contrib.auth.forms import AuthenticationForm
from django.contrib import messages
from .forms import RegisterForm
from django.contrib.auth.decorators import login_required
from .forms import UpdateProfileForm
from online_enrollment.models import Student
from online_enrollment.forms import StudentForm
from django.shortcuts import get_object_or_404


def register_user(request):
  if request.method == 'POST':
    form = RegisterForm(request.POST)
    if form.is_valid():
      form.save()
      messages.success(request, 'Account created successfully! You can now log in.')
      return redirect ('login_user')
    else:
      messages.error(request, 'Please correct the errors below.')

  else:
    form = RegisterForm()
  
  return render(request, 'accounts/register.html', {'form': form})
     

def login_user(request):
  if request.method == 'POST':
    form = AuthenticationForm(request, data=request.POST)
    if form.is_valid():
      username = form.cleaned_data.get('username')
      password = form.cleaned_data.get('password')
      user = authenticate(username=username, password=password)
      if user is not None:
        login (request, user)
        messages.success(request, f'Welcome Back, {username}!')
        return redirect('dashboard')
      else:
        messages.error(request, 'Invalid Username and Password.')
    
    else:
      messages.error (request, 'Invalid input.')
  
  else:
    form = AuthenticationForm()
  return render(request, 'accounts/login.html', {'form': form}) 


def logout_user(request):
  logout(request)
  messages.info(request, 'You have been logged out')
  return redirect('login_user')

def dashboard(request):
  return render(request, 'accounts/dashboard.html')

@login_required
def profile_view(request):
    return render(request, 'accounts/profile.html', {"user": request.user})

@login_required
def edit_profile(request):
    if request.method == 'POST':
        form = UpdateProfileForm(request.POST, instance=request.user)
        if form.is_valid():
            form.save()
            messages.success(request, "Profile updated successfully!")
            return redirect('profile')
        else:
            messages.error(request, "Please correct the errors below.")
    else:
        form = UpdateProfileForm(instance=request.user)

    return render(request, "accounts/edit_profile.html", {"form": form})

@login_required
def subjects_view(request):
    return render(request, 'accounts/subjects.html')

@login_required
def student_tab(request):
    students = Student.objects.all()
    form = None
    student = None

    if 'add' in request.GET:
        form = StudentForm(request.POST or None)
        if request.method == 'POST' and form.is_valid():
            form.save()
            return redirect('student_tab')

    elif 'edit' in request.GET:
        student = get_object_or_404(Student, pk=request.GET.get('edit'))
        form = StudentForm(request.POST or None, instance=student)
        if request.method == 'POST' and form.is_valid():
            form.save()
            return redirect('student_tab')

    elif 'delete' in request.GET:
        student = get_object_or_404(Student, pk=request.GET.get('delete'))
        if request.method == 'POST':
            student.delete()
            return redirect('student_tab')

    return render(request, 'accounts/student_tab.html', {
        'students': students,
        'form': form,
        'student': student,
        'active_tab': 'students',
    })
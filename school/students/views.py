from django.shortcuts import render, redirect, get_object_or_404
from .models import Student
from .forms import StudentForm
from django.contrib.auth.forms import AuthenticationForm
from django.contrib.auth import login, logout
from .forms import RegisterForm
from django.contrib.auth.decorators import login_required


def public_dog_list(request):
    dogs = Student.objects.all().order_by('id')
    return render(request, 'dog_list.html', {'dogs': dogs})


def dog_detail(request, id):
    dog = get_object_or_404(Student, id=id)
    return render(request, 'dog_detail.html', {'dog': dog})


@login_required
def admin_dog_list(request):
    if request.method == 'POST':
        form = StudentForm(request.POST, request.FILES)
        if form.is_valid():
            dog = form.save(commit=False)
            dog.save()
            return redirect('admin_dog_list')
    else:
        form = StudentForm()

    dogs = Student.objects.all().order_by('id')
    return render(request, 'admin_dog_list.html', {'form': form, 'dogs': dogs})


@login_required
def edit_dog(request, id):
    dog = get_object_or_404(Student, id=id)

    if request.method == 'POST':
        form = StudentForm(request.POST, request.FILES, instance=dog)
        if form.is_valid():
            dog = form.save(commit=False)
            dog.save()
            return redirect('admin_dog_list')
    else:
        form = StudentForm(instance=dog)

    return render(request, 'edit_student.html', {'form': form, 'dog': dog})


@login_required
def delete_dog(request, id):
    dog = get_object_or_404(Student, id=id)
    dog.delete()
    return redirect('admin_dog_list')


def register(request):
    if request.method == 'POST':
        form = RegisterForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect('login')
    else:
        form = RegisterForm()

    return render(request, 'register.html', {'form': form})


def user_login(request):
    if request.method == 'POST':
        form = AuthenticationForm(request, data=request.POST)

        if form.is_valid():
            user = form.get_user()
            login(request, user)
            return redirect('admin_dog_list')
    else:
        form = AuthenticationForm()

    return render(request, 'login.html', {'form': form})


def user_logout(request):
    logout(request)
    return redirect('public_dog_list')
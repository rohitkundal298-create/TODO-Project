from django.shortcuts import render, redirect
from .models import Task
from django.contrib.auth import authenticate, login, logout
from django.contrib.auth.models import User
from django.contrib.auth.decorators import login_required


# 🏠 HOME (task list + add + search)
@login_required(login_url='/login/')
def home(request):

    # ADD TASK
    if request.method == "POST":
        title = request.POST.get('title')
        if title:
            Task.objects.create(title=title, user=request.user)
        return redirect('/')

    # SEARCH
    query = request.GET.get('q')
    if query:
        tasks = Task.objects.filter(user=request.user, title__icontains=query)
    else:
        tasks = Task.objects.filter(user=request.user)

    return render(request, 'home.html', {'tasks': tasks})


# ✅ COMPLETE TASK
@login_required(login_url='/login/')
def complete_task(request, id):
    task = Task.objects.get(id=id, user=request.user)
    task.completed = not task.completed
    task.save()
    return redirect('/')


# ❌ DELETE TASK
@login_required(login_url='/login/')
def delete_task(request, id):
    task = Task.objects.get(id=id, user=request.user)
    task.delete()
    return redirect('/')


# ✏️ UPDATE TASK
@login_required(login_url='/login/')
def update_task(request, id):
    task = Task.objects.get(id=id, user=request.user)

    if request.method == "POST":
        title = request.POST.get('title')
        if title:
            task.title = title
            task.save()
        return redirect('/')

    return render(request, 'update.html', {'task': task})


# 🔐 REGISTER
def register_view(request):
    if request.method == "POST":
        username = request.POST.get('username')
        password = request.POST.get('password')

        # username already exists check
        if User.objects.filter(username=username).exists():
            return render(request, 'register.html', {
                'error': 'Username already exists'
            })

        user = User.objects.create_user(username=username, password=password)
        login(request, user)
        return redirect('/')

    return render(request, 'register.html')


# 🔑 LOGIN
def login_view(request):
    if request.method == "POST":
        username = request.POST.get('username')
        password = request.POST.get('password')

        user = authenticate(request, username=username, password=password)

        if user is not None:
            login(request, user)
            return redirect('/')
        else:
            return render(request, 'login.html', {
                'error': 'Invalid username or password'
            })

    return render(request, 'login.html')


# 🚪 LOGOUT
def logout_view(request):
    logout(request)
    return redirect('/login/')
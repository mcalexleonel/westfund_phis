from django.shortcuts import redirect, render
from .models import User
from .forms import UserForm, UserEditForm
from django.contrib.auth.decorators import login_required


# profile page
@login_required
def profile(request):
    return render(request, 'user/profile.html')

# profile settings page
@login_required
def profileSettings(request):
    return render(request, 'user/settings.html')

# user list
@login_required
def all(request):
    users = User.objects.all()
    count_users = len(users)
    return render(request, 'user/list.html',{'users':users,'count_users':count_users})

# new user
@login_required
def create(request):
    return render(request, 'user/create.html')

# insert user
@login_required
def store(request):
    if request.method == 'POST':
        user = UserForm(request.POST)
        if user.is_valid():
            user.save()
            return redirect('/user/list')            
        else:           
            return render(request, 'user/create.html', {'form': user})

# show user by id
@login_required
def show(request, id):
    user = User.objects.get(id=id)
    return render(request, 'user/edit.html',{'user':user})

# update user
@login_required
def update(request, id):
    user = User.objects.get(id=id)
    if request.method == 'POST':
        userForm = UserEditForm(request.POST, instance=user)
        if userForm.is_valid():
            userForm.save()
            return redirect('/user/list')
        else:            
            return render(request, 'user/edit.html',{'user':user, 'form': userForm})

# delete user
@login_required
def destroy(request, id):
    user = User.objects.get(id=id)
    user.delete()
    return redirect('/user/list')


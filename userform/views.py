from django.shortcuts import render, redirect
from .forms import UserForm
from .models import UserDetail

def register(request):
    if request.method == "POST":
        form = UserForm(request.POST)
        if form.is_valid():
            user = form.save()
            return redirect('success', user_id=user.id)
    else:
        form = UserForm()
    return render(request, 'register.html', {'form': form})

def success(request, user_id):
    user = UserDetail.objects.get(id=user_id)
    return render(request, 'success.html', {'user': user})

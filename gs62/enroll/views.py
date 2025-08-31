from django.shortcuts import render
# from django.contrib.auth.forms import UserCreationForm
from .forms import Signup
from django.contrib import messages


# Create your views here.

def sign_up(request):
    if request.method == 'POST':
        fm = Signup(request.POST)
        if fm.is_valid():
            fm.save()
            messages.success(request,'Account created successfull!!')
    else:
        fm = Signup()
    return render(request,'enroll/signup.html',{'form':fm})

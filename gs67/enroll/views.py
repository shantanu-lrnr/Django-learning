from django.shortcuts import render,HttpResponseRedirect
# from django.contrib.auth.forms import UserCreationForm
from .forms import Signup,EditUserProfileForm,EditAdminProfileForm
from django.contrib import messages
from django.contrib.auth.forms import AuthenticationForm
from django.contrib.auth import authenticate,login,logout,update_session_auth_hash
from django.contrib.auth.models import User,Group


# Create your views here.


# Sign up view function
def sign_up(request):
    if request.method == 'POST':
        fm = Signup(request.POST)
        if fm.is_valid():
            messages.success(request,'Account created successfull!!')
            user = fm.save()
            group = Group.objects.get(name='Editor')
            user.groups.add(group)
    else:
        fm = Signup()
    return render(request,'enroll/signup.html',{'form':fm})

# Login view function
def user_login(request):
    if not request.user.is_authenticated:
        if request.method == 'POST':
            fm = AuthenticationForm(request=request,data = request.POST)
            if fm.is_valid():
                uname = fm.cleaned_data['username']
                upass = fm.cleaned_data['password']
                user = authenticate(username=uname,password=upass)
                if user is not None:
                    login(request,user)
                    messages.success(request,'Logged in successful..')
                    return HttpResponseRedirect('/dashboard/')
        else:
            fm = AuthenticationForm() 
        return render(request,'enroll/userlogin.html',{'form':fm})
    else:
        return HttpResponseRedirect('/dashboard/')

# Dashboard
def user_dashboard(request):
    if request.user.is_authenticated:
        return render(request,'enroll/dashboard.html',{'user':request.user})
    else:
        return HttpResponseRedirect('/login/')

# Log out

def user_logout(request):
    logout(request)
    return HttpResponseRedirect('/login/')




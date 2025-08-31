from django.shortcuts import render,HttpResponseRedirect
# from django.contrib.auth.forms import UserCreationForm
from .forms import Signup,EditUserProfileForm,EditAdminProfileForm
from django.contrib import messages
from django.contrib.auth.forms import AuthenticationForm,PasswordChangeForm,SetPasswordForm,UserChangeForm
from django.contrib.auth import authenticate,login,logout,update_session_auth_hash
from django.contrib.auth.models import User


# Create your views here.


# Sign up view function
def sign_up(request):
    if request.method == 'POST':
        fm = Signup(request.POST)
        if fm.is_valid():
            fm.save()
            messages.success(request,'Account created successfull!!')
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
                    messages.success(request,'Logged in successful!!')
                    return HttpResponseRedirect('/profile/')
        else:
            fm = AuthenticationForm()
            
        return render(request,'enroll/userlogin.html',{'form':fm})
    else:
        return HttpResponseRedirect('/profile/')

# profile
def user_profile(request):
    if request.user.is_authenticated:
        if request.method == 'POST':
            if request.user.is_superuser == True:
                fm = EditAdminProfileForm(request.POST,instance=request.user)
                users = User.objects.all()
            else:
                fm = EditUserProfileForm(request.POST,instance= request.user)
                users = None

            if fm.is_valid():
                messages.success(request,'Profile Updated')
                fm.save()
        else:
            if request.user.is_superuser == True:
                users = User.objects.all()
                fm = EditAdminProfileForm(instance=request.user)
            else:
                users = None
                fm = EditUserProfileForm(instance=request.user)
        return render(request,'enroll/profile.html',{'name':request.user.username,'form':fm,'users':users})
    else:
        return HttpResponseRedirect('/login/')

# Log out

def user_logout(request):
    logout(request)
    return HttpResponseRedirect('/login/')

# Change password with old password

def change_pass(request):
    if  request.user.is_authenticated:
        if request.method == 'POST':
            fm = PasswordChangeForm(user=request.user,data=request.POST)
            if fm.is_valid():
                fm.save()
                update_session_auth_hash(request,fm.user)
                messages.success(request,'Password changed successfully')
                return HttpResponseRedirect('/profile/')
        else:
            fm = PasswordChangeForm(user=request.user)
        return render(request,'enroll/changepass.html',{'form':fm})
    else:
        return HttpResponseRedirect('/login/')
    
def user_details(request,id,name):
    if request.user.is_authenticated:
        pi = User.objects.get(pk = id)
        fm = EditAdminProfileForm(instance=pi)
        return render(request,'enroll/userdetails.html',{'form':fm,'name':name})
    else:
        return HttpResponseRedirect('/login/')

    

# Change password with new password




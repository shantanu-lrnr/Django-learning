from django.shortcuts import render,HttpResponseRedirect
from django.contrib.auth.forms import UserCreationForm,AuthenticationForm
from django.contrib.auth.models import User,Group
from .models import Blog
from .forms import Signup,BlogForm
from django.contrib.auth import login,logout,authenticate


# Create your views here.


def home(request):
    data = Blog.objects.all()
    return render(request,'blogging/home.html',{'data':data})

def about(request):
    return render(request,'blogging/about.html')

def contact(request):
    return render(request,'blogging/contact.html')

def sign_up(request):
    if request.method == 'POST':
        fm = Signup(request.POST)
        if fm.is_valid():
            user = fm.save()
            group = Group.objects.get(name='Author')
            user.groups.add(group)
    else:
         fm = Signup()
    return render(request,'blogging/signup.html',{'form':fm})

def log_in(request):
    if request.method=='POST':
        fm = AuthenticationForm(request=request,data=request.POST)
        if fm.is_valid():
            uname = fm.cleaned_data['username']
            upass = fm.cleaned_data['password']
            user = authenticate(username=uname,password=upass)
            if user:
                login(request,user)
                return HttpResponseRedirect('/dashboard/')
    else:
        fm = AuthenticationForm()
    return render(request,'blogging/login.html',{'form':fm})


def user_dashboard(request):
    if request.user.is_authenticated:
        data = Blog.objects.all()
        return render(request,'blogging/dashboard.html',{'data':data,'name':request.user})
    else:
        return HttpResponseRedirect('/login/')

def log_out(request):
    logout(request)
    return HttpResponseRedirect('/')

def add_post(request):
    if request.method=='POST':
        fm = BlogForm(request.POST,request.FILES)
        if fm.is_valid():
            fm.save()
            return HttpResponseRedirect('/addpost/')
    else:
        fm = BlogForm()
    return render(request,'blogging/addpost.html',{'form':fm})

def update_post(request,id):
    if request.method == 'POST':
        pi = Blog.objects.get(pk=id)
        fm = BlogForm(request.POST,request.FILES,instance=pi)
        if fm.is_valid():
            fm.save()
    else:
        pi = Blog.objects.get(pk=id)
        fm = BlogForm(instance=pi)
    return render(request,'blogging/updatepost.html',{'form':fm})

def delete_post(request,id):
    pi = Blog.objects.get(pk = id)
    pi.delete()
    return HttpResponseRedirect('/dashboard/')








    


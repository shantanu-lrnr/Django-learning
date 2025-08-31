from django.shortcuts import render,HttpResponseRedirect
from .forms import PostForm, SignupForm,LoginForm
from django.contrib.auth.forms import AuthenticationForm
from django.contrib import messages
from django.contrib.auth import login,logout,authenticate
from .models import Post
from django.contrib.auth.models import Group
from django.core.cache import cache
from blog import signals
# Create your views here.


def home(request):
    posts = Post.objects.all()
    signals.notification.send(sender=None,request=request)
    return render(request,'blog/home.html',{'posts':posts})

def about(request):
    return render(request,'blog/about.html')


def contact(request):
    return render(request,'blog/contact.html')


def dashboard(request):
    if request.user.is_authenticated:
        posts = Post.objects.all()
        user = request.user
        full_name = user.get_full_name()
        gps = user.groups.all()
        # ip = request.session.get('ip',0)
        ct = cache.get('count',version=user.pk)
        return render(request,'blog/dashboard.html',{'posts':posts,'fullname':full_name,'groups':gps,'ct':ct})
    else:
        return HttpResponseRedirect('/login/')

def user_logout(request):
    logout(request)
    return HttpResponseRedirect('/')

def user_signup(request):
    if request.method == 'POST':
        form = SignupForm(request.POST)
        if form.is_valid():
            messages.success(request,"Congratulations you're an author now..")
            user = form.save()
            group = Group.objects.get(name='Author')
            user.groups.add(group)
            return HttpResponseRedirect('/signup/')
    else:
        form = SignupForm()
    return render(request,'blog/signup.html',{'form':form})

def user_login(request):
    if not request.user.is_authenticated:
        if request.method == 'POST':
            form = LoginForm(request=request,data = request.POST)
            if form.is_valid():
                nm = form.cleaned_data['username']
                ps = form.cleaned_data['password']
                user = authenticate(username=nm,password=ps)
                if user:
                    login(request,user)
                    messages.success(request,'Logged in successfully!!')
                    return HttpResponseRedirect('/dashboard/')
        else:
            form = LoginForm()
        return render(request,'blog/login.html',{'form':form})
    else:
        return HttpResponseRedirect('/dashboard/')
    
def add_post(request):
    if request.user.is_authenticated:
        if request.method == 'POST':
            form = PostForm(request.POST,request.FILES)
            if form.is_valid():
                title = form.cleaned_data['title']
                desc = form.cleaned_data['desc']
                photo = form.cleaned_data['profile_picture']
                pst = Post(title=title,desc=desc,profile_picture=photo)
                pst.save()
                messages.success(request,'Your Post added successfully!!')
                return HttpResponseRedirect('/addpost/')
        else:
            form = PostForm()
        return render(request,'blog/addpost.html',{'form':form})
    else:
        return HttpResponseRedirect('/login/')

def update_post(request,id):
    if request.user.is_authenticated:
        if request.method == 'POST':    
            post = Post.objects.get(pk=id)
            form = PostForm(request.POST,request.FILES,instance=post)
            if form.is_valid():
                form.save()
                messages.success(request,'Updated Successfully!!')
        else:
            post = Post.objects.get(pk=id)
            form = PostForm(instance=post)
        return render(request,'blog/updatepost.html',{'form':form})
    else:
        return HttpResponseRedirect('/login/')


def delete_post(request,id):
    if request.user.is_authenticated:
        if request.method=='POST':
            post = Post.objects.get(pk=id)
            post.delete()
            return HttpResponseRedirect('/dashboard/')
    else:
        return HttpResponseRedirect('/login/')
    
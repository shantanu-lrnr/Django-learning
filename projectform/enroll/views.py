from django.shortcuts import render,redirect
from .forms import Registration
from django.contrib import messages
from .models import User

# Create your views here.


def show_form(request):
    if request.method == 'POST':
        fm = Registration(request.POST,request.FILES)
        if fm.is_valid():
            fm.save()
            messages.success(request,'Your form has been Submitted Successfully..!')
            return redirect('/registration/')
    else:
        fm = Registration()

    return render(request,'enroll/form.html',{'form':fm})

def data(request):
    data = User.objects.all()
    return render(request,'enroll/showdata.html',{'data':data})

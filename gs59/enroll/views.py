from django.shortcuts import render,HttpResponseRedirect
from .forms import StudentRegistration
from .models import User
from django.contrib import messages



# Create your views here.


def showformdata(request):

    messages.info(request,'Now you can Login')
    messages.success(request,'Update ho gaya ha')
    messages.warning(request,'this is warning')
    messages.error(request,'This is an error')
    fm = StudentRegistration()

    storage = messages.get_messages(request)
    for msg in storage:
        print(msg)

    return render(request,'enroll/userregistration.html',{'form':fm})


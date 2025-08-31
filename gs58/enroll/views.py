from django.shortcuts import render,HttpResponseRedirect
from .forms import StudentRegistration
from .models import User
from django.contrib import messages



# Create your views here.


def showformdata(request):
    if request.method == 'POST':
        fm = StudentRegistration(request.POST)
        if fm.is_valid():
            nm = fm.cleaned_data['name']
            em = fm.cleaned_data['email']
            pw = fm.cleaned_data['password']
            reg = User(name = nm,email=em,password=pw)
            reg.save()
            messages.info(request,'You can log in now!!!')
            print(messages.get_level(request))

            #set level for debug for use it
            messages.set_level(request,messages.DEBUG)
            messages.debug(request,'this is debug')
            print(messages.get_level(request))

            # return HttpResponseRedirect('/registration/')
    else:
        fm = StudentRegistration()

    return render(request,'enroll/userregistration.html',{'form':fm})


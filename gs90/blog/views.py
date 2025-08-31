from django.shortcuts import render,HttpResponse
from blog import signals

# Create your views here.


def home(request):
    signals.notification.send_robust(sender=None,request=request,user=['shantanu'],age=21)
    return HttpResponse('This is our home page')

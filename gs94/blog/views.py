from django.shortcuts import render,HttpResponse
from django.template.response import TemplateResponse

# Create your views here.

def home(request):
    print('I am home view')
    return HttpResponse('This is home page')

def excp(request):
    print('This is exception view')
    a = 10/0
    return HttpResponse('this id excp views')

def user_info(request):
    print('I am User info view')
    context = {'name':'Shantanu'}
    return TemplateResponse(request,'blog/info.html',context)
    # return render(request,'blog/info.html',context)

    
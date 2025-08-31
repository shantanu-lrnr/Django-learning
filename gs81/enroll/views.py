from django.shortcuts import render
from django.views.decorators.cache import cache_page

# Create your views here.

def home(request):
    return render(request,'enroll/home.html')

# @cache_page(30)
def course(request):
    return render(request,'enroll/course.html')

def result(request):
    return render(request,'enroll/result.html')

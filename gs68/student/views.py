from django.shortcuts import render
from datetime import datetime,timedelta,timezone

# Create your views here.

def setcookie(request):
    response = render(request,'student/setcookie.html')
    # response.set_cookie('name','vipul')
    # response.set_cookie('lname','murgibaaz')
    response.set_cookie('lname','learner',expires=datetime.now(timezone.utc) + timedelta(days = 2))
    return response


def getcookie(request):
    # name = request.COOKIES['name']   
    # name = request.COOKIES.get('name')
    name = request.COOKIES.get('name','Guest')
    return render(request,'student/getcookie.html',{'name':name})


def delcookie(request):
    response = render(request,'student/delcookie.html')
    response.delete_cookie('name')
    return response



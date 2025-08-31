from django.shortcuts import render
from django.core.cache import cache


# Create your views here.

# def home(request):
#     mv = cache.get('movie','has_expired')
#     if mv == 'has_expired':
#         cache.set('movie','Avatar',30)
#         mv = cache.get('movie')

#     return render(request,'enroll/course.html',{'mv': mv})


# def home(request):
#     mv = cache.get_or_set('fees',2001,30)
#     mv1 = cache.get_or_set('fees',5000,30,version=2)
#     return render(request,'enroll/course.html',{'mv': mv,'mv1':mv1})


# def home(request):
#     data =  {'name':'shantanu','roll':21}
#     cache.set_many(data,30)
#     sv = cache.get_many(data)
#     return render(request,'enroll/course.html',{'stu': sv})


# def home(request):
#     # cache.delete('fees')
#     cache.delete_many(['name','roll'])
#     return render(request,'enroll/course.html')

# def home(request):
#     # cache.set('roll',100,30)
#     sv = cache.get('roll')
#     # sv = cache.decr('roll',delta=1)
#     # sv = cache.incr('roll',delta=1)
#     print(sv)
#     return render(request,'enroll/course.html')

def home(request):
    cache.clear()
    return render(request,'enroll/course.html')



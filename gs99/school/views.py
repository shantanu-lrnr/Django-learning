from django.shortcuts import render
from .models import Student
from django.db.models import Avg,Sum,Min,Max,Count

# Create your views here.

def home(request):
    # student_data = Student.objects.all()
    # average = student_data.aggregate(Avg('marks'))
    # total = student_data.aggregate(Sum('marks'))
    # maximum = student_data.aggregate(Max('marks'))
    # minimum = student_data.aggregate(Min('marks'))
    # totalcount = student_data.aggregate(Count('marks'))

    # context={
    #     'student_data':student_data,
    #     'average':average,
    #     'total':total,
    #     'maximum':maximum,
    #     'minimum':minimum,
    #     'totalcount':totalcount,
    # }


    # student_data = Student.objects.all()
    # average = student_data.aggregate(avg =Avg('marks'))
    # total = student_data.aggregate(sum = Sum('marks'))
    # maximum = student_data.aggregate(max = Max('marks'))
    # minimum = student_data.aggregate(min = Min('marks'))
    # totalcount = student_data.aggregate(count = Count('marks'))

    # context = {'students':student_data,
    #            'average':average,
    #            'total':total,
    #            'maximum':maximum,
    #            'minimum':minimum,
    #            'totalcount':totalcount
    #            }
    # print(context)


    student_data = Student.objects.all()
    whole_data = student_data.aggregate(avg =Avg('marks'),sum = Sum('marks'),max = Max('marks'),min = Min('marks'),count = Count('marks'))
    print(whole_data)

    context = {'student_data':student_data,
               'whole':whole_data
               }
    
    print('Return:',student_data)
    print('----------------------')
    print('SQL query:',student_data.query)
    return render(request,'school/home.html',context)


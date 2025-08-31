from django.shortcuts import render
from .models import Student
from datetime import date,time

# Create your views here.

def home(request):
    # student_data = Student.objects.all()


    # student_data = Student.objects.filter(name__exact = 'Ali') 
    # student_data = Student.objects.filter(name__iexact = 'ali')

    # student_data = Student.objects.filter(name__contains = 'u')
    # student_data = Student.objects.filter(name__icontains = 'nU')

    # student_data = Student.objects.filter(id__in=[1,2,5,15])
    # student_data = Student.objects.filter(name__in=['Sonam','Ali','Rahul','Karan'])
    # student_data = Student.objects.filter(marks__in=[60])
    # student_data = Student.objects.filter(marks__in=[60,70])



    # student_data = Student.objects.filter(marks__gt=60)
    # student_data = Student.objects.filter(marks__gte=60).order_by('marks')


    # student_data = Student.objects.filter(marks__lt=60)
    # student_data = Student.objects.filter(marks__lte=60)

    # student_data = Student.objects.filter(name__startswith='s')
    # student_data = Student.objects.filter(name__istartswith='s')


    # student_data = Student.objects.filter(name__endswith='l')
    # student_data = Student.objects.filter(name__iendswith='L')


    # student_data = Student.objects.filter(passdate__range=('2024-04-02','2024-05-05'))
    # student_data = Student.objects.filter(marks__range=('40','80'))

    # student_data = Student.objects.filter(admdatetime__date=date(2024,1,3))
    # student_data = Student.objects.filter(admdatetime__date__gt=date(2024,1,2))


    # student_data = Student.objects.filter(passdate__year=2024)
    # student_data = Student.objects.filter(passdate__year=2023)
    # student_data = Student.objects.filter(passdate__year__gt=2023)
    # student_data = Student.objects.filter(passdate__year__gte=2023)


    # student_data = Student.objects.filter(passdate__month = 4)
    # student_data = Student.objects.filter(passdate__month__gt = 4)
    # student_data = Student.objects.filter(passdate__month__gte = 4)


    # student_data = Student.objects.filter(passdate__day = 2)
    # student_data = Student.objects.filter(passdate__day__gt = 2)
    # student_data = Student.objects.filter(passdate__day__gte = 2)


    # student_data = Student.objects.filter(passdate__week = 14)
    # student_data = Student.objects.filter(passdate__week__gt = 14)

    # student_data = Student.objects.filter(passdate__week_day = 5)
    # student_data = Student.objects.filter(passdate__week_day__gt = 5)


    # student_data = Student.objects.filter(passdate__quarter = 1)
    # student_data = Student.objects.filter(passdate__quarter = 2)



    # student_data = Student.objects.filter(admdatetime__time=time(6,00))
    # student_data = Student.objects.filter(admdatetime__time__gt=time(6,00))
    # student_data = Student.objects.filter(admdatetime__time__gt=time(21,17))
    

    # student_data = Student.objects.filter(admdatetime__hour=21)
    # student_data = Student.objects.filter(admdatetime__hour=6)
    student_data = Student.objects.filter(admdatetime__hour__gt=5)

    # student_data = Student.objects.filter(admdatetime__minute__gt=20)

    # student_data = Student.objects.filter(admdatetime__second__gt=20)

    # student_data = Student.objects.filter(roll__isnull=False)
    # student_data = Student.objects.filter(marks__isnull=False)

    print('Return:',student_data)
    print('----------------------')
    print('SQL query:',student_data.query)
    return render(request,'school/home.html',{'students':student_data})


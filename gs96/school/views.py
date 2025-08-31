from django.shortcuts import render
from .models import Student,Teacher
from django.db.models import Q

# Create your views here.


def home(request):
    # data = Student.objects.all()
    # data = Student.objects.all()[:5]

    # data = Student.objects.filter(name='Shantanu')
    # data = Student.objects.filter(marks=60)

    # data = Student.objects.exclude(marks=60)



    # data = Student.objects.order_by('marks')
    # data = Student.objects.order_by('-marks')
    # data = Student.objects.order_by('-pass_date')
    # data = Student.objects.order_by('?')
    # data = Student.objects.order_by('name')

    # data = Student.objects.order_by('name').reverse()
    # data = Student.objects.order_by('name')[:5]
    # data = Student.objects.order_by('id').reverse()[:5]


    # data = Student.objects.values()
    # data = Student.objects.values('id','name','city')
    # data = Student.objects.values_list()
    # data = Student.objects.values_list('id','name')
    # data = Student.objects.values_list('id','name',named=True)
    # data = Student.objects.values_list('name',named=True)
    # data = Student.objects.values_list(named=True)
    # data = Student.objects.values_list('name',flat=True)

    # data = Student.objects.distinct()

    # data = Student.objects.using('default').all()


    # data = Student.objects.dates('pass_date','month')
    # data = Student.objects.dates('pass_date','year')
    # data = Student.objects.dates('pass_date','week')
    # data = Student.objects.dates('pass_date','day',"DESC")

    # data = Student.objects.none()



    ################### SECOND TABLE 'Teacher' STARTED ###########################
    # qs1 = Student.objects.values_list('id','name',named=True)
    # qs2 = Teacher.objects.values_list('id','name',named=True)
    # data = qs2.union(qs1)

    # qs1 = Student.objects.values_list('id','name',named=True)
    # qs2 = Teacher.objects.values_list('id','name',named=True)
    # data = qs2.union(qs1,all=True)

    # qs1 = Student.objects.values_list('id','name',named=True)
    # qs2 = Teacher.objects.values_list('id','name',named=True)
    # data = qs2.intersection(qs1)


    # qs1 = Student.objects.values_list('id','name',named=True)
    # qs2 = Teacher.objects.values_list('id','name',named=True)
    # data = qs2.difference(qs1)



    #############AND,OR Operators###########################

    # data = Student.objects.filter(id=6) & Student.objects.filter(roll=26)
    # data = Student.objects.filter(id=6,roll=26)
    # data = Student.objects.filter(Q(id=6) & Q(roll=26))

    # data = Student.objects.filter(id=6) | Student.objects.filter(roll=28)
    data = Student.objects.filter(Q(id=6) | Q(roll=26))
    # data = Student.objects.filter(Q(id=6) | Q(roll=28))

    print('Student Data:',data)
    print('-------------------------')
    print('SQL query:',data.query)
    return render(request,'school/home.html',{'data':data})
from django.shortcuts import render
from .models import Student

# Create your views here.


def home(request):

    # data = Student.objects.get(pk=1)
    # data = Student.objects.get(name='Shantanu')
    # data = Student.objects.get(marks=33)

    # data = Student.objects.all().explain()
    # data = Student.objects.first()

    # data = Student.objects.last()
    # data = Student.objects.order_by('marks').reverse().last()
    # data = Student.objects.order_by('-marks').last()

    # data = Student.objects.order_by('name').first()


    # data = Student.objects.latest('pass_date')
    # data = Student.objects.latest('pass_date','id')
    # data = Student.objects.latest('name')
    # data = Student.objects.latest('marks')


    # data = Student.objects.earliest('pass_date')
    # data = Student.objects.earliest('name')
    # data = Student.objects.earliest('marks')


    # data = Student.objects.all()
    # # print(data.exists())
    # one_data = Student.objects.get(pk=1)
    # print(data.filter(pk=one_data.pk).exists())


    # data = Student.objects.all()
    # for dt in data:
    #     print(dt.name)

    # data = Student.objects.values()
    # for dt in data:
    #     print(dt['name'])


    # data = Student.objects.create(name='Elon',roll=60,city='California',marks=100,pass_date="2024-11-23")
    # data,created = Student.objects.get_or_create(name='scarlet',roll=59,city='LA',marks=65,pass_date="2024-11-20")
    # print(created)


    # data = Student.objects.filter(id=14).update(city='delhi')
    # data = Student.objects.filter(id=8).update(name='Jeff',marks=85,city='london')
    # data = Student.objects.filter(marks=75).update(city='Pass')


    # data,created = Student.objects.update_or_create(
    # id=14,name='Govinda',
    # defaults={'name':'Govinda1','city':'Mumbai'}
    # )
    # print(created)

    # data,created = Student.objects.update_or_create(
    # id=14,
    # defaults={'name':'Govinda2','city':'Mumbai'}
    # )
    # print(created)


    # data,created = Student.objects.update_or_create(
    # id=22,name='Natasha',
    # defaults={'roll': 40,'marks':99,'city':'Noida','pass_date':'2024-10-23'}
    # )
    # print(created)

    # data,created = Student.objects.update_or_create(
    # id=15,name='Loki',
    # defaults={'name':'Thor','roll': 66,'marks':99,'city':'Noida','pass_date':'2024-10-23'}
    # )
    # print(created)

    # data,created = Student.objects.update_or_create(
    # id=15,name='captain',
    # defaults={'id':16,'name':'spidey','roll': 69,'marks':99,'city':'Noida','pass_date':'2024-10-23'}
    # )
    # print(created)


    # objs = [
    #       Student(name='Vishaka',roll=100,city='Meerut',marks=87,pass_date='2024-11-19'),
    #       Student(name='Sahil',roll=117,city='Bokaro',marks=50,pass_date='2024-11-11'),
    #       Student(name='Kumar',roll=118,city='Dhanbad',marks=30,pass_date='2024-11-12'),
    #  ]
    # data = Student.objects.bulk_create(objs)


    # all_student_data = Student.objects.all()
    # for stu in all_student_data:
    #     stu.city = 'New York'
    # data = Student.objects.bulk_update(all_student_data,['city'])


    # data = Student.objects.in_bulk([40],field_name='roll')
    # data = Student.objects.in_bulk([1,2])
    # print(data[1].name)
    # print(data[2].name)
    # data = Student.objects.in_bulk([])
    # data = Student.objects.in_bulk()


    # data = Student.objects.get(pk=20).delete()
    # data = Student.objects.filter(marks=75).delete()
    # data = Student.objects.all().delete()

    data = Student.objects.all()
    print(data.count())

    print('Student Data:',data)
    print('-------------------------')
    return render(request,'school/home.html',{'dt':data})
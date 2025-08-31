from django.shortcuts import render
from .models import Student
from django.db.models import Q

# Create your views here.

def home(request):
    # student_data = Student.objects.filter(Q(id=6) & Q(roll=106))
    # student_data = Student.objects.filter(Q(id=6) & Q(roll=107))

    # student_data = Student.objects.filter(Q(id=6) | Q(roll=106))
    # student_data = Student.objects.filter(Q(id=6) | Q(roll=107))

    # student_data = Student.objects.filter(~Q(id=6))
    # student_data = Student.objects.filter(Q(city='Bokaro')&Q(marks__gt=50))
    student_data = Student.objects.filter(Q(city='Bokaro')&Q(marks__gt=50))
    # student_data = Student.objects.filter(city='Bokaro',marks__gt=50)

    
    print('Return:',student_data)
    print('----------------------')
    print('SQL query:',student_data.query)
    return render(request,'school/home.html',{'students':student_data})

from django.shortcuts import render
from .models import Student

# Create your views here.

def home(request):
    # student_data = Student.objects.all()
    student_data = Student.students.get_stu_roll_range(102,104)
    # student_data = Student.objects.get_stu_roll_range(102,104)
    print(student_data.query)
    return render(request,'school/home.html',{'students':student_data})


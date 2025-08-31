from django.shortcuts import render
from .models import Student,ProxyStudent

# Create your views here.

def home(request):
    # student_data = Student.objects.all()
    # student_data = ProxyStudent.objects.all()
    student_data = ProxyStudent.students.get_stu_roll_range(102,104)
    # student_data = ProxyStudent.students.get_exact_row(102)
    # student_data = ProxyStudent.students.filter(name__istartswith='r')
    # student_data = ProxyStudent.students.start_with('k')
    # student_data = ProxyStudent.students.all()
    # print(student_data.query)
    return render(request,'school/home.html',{'students':student_data})


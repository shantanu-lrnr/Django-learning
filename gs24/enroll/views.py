from django.shortcuts import render
# from enroll.models import Student
from .models import Student

# Create your views here.
def studentinfo(request):
    stud = Student.objects.all()
    # stud = Student.objects.order_by('stuname')
    # stud = Student.objects.filter(stuname="shantanu")
    # stud = Student.objects.get(pk=2)
    print("My output: ",stud)
    print(type(stud))
    print(list(stud))
    return render(request,'enroll/studetails.html',{'stu':stud})
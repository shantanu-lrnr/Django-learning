from django.shortcuts import render

# Create your views here.


def setsession(request):
    request.session['name'] = 'Shantanu'
    request.session['lname'] = 'Learner'
    return render(request,'student/setsession.html')

def getsession(request):
    # name = request.session['name']
    # name = request.session.get('name')
    # lname = request.session.get('lname')
    name = request.session.get('name','Guest')
    lname = request.session.get('lname','Guest')
    return render(request,'student/getsession.html',{'name':name,'lname':lname})

def delsession(request):
    if 'lname' in request.session:
        del request.session['lname']
    return render(request,'student/delsession.html')




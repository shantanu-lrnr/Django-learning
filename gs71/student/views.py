from django.shortcuts import render

# Create your views here.


def setsession(request):

    request.session['name'] = 'Shantanu'
    request.session['lname'] = 'Learner'

    return render(request,'student/setsession.html')

def getsession(request):

    name = request.session.get('name')
    keys = request.session.keys()
    items = request.session.items()
    # age = request.session.setdefault('age',26)

    return render(request,'student/getsession.html',{'name':name,'keys':keys,'items':items})

def delsession(request):
    # if 'name' in request.session:
    #     del request.session['name']
    request.session.flush()
    request.session.clear_expired()



    return render(request,'student/delsession.html')




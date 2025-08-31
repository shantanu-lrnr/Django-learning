from django.shortcuts import render

# Create your views here.


def home(request):
    ct = request.session.get('name',0)
    newcount = ct + 1
    request.session['name'] = newcount
    return render(request,'mycount/home.html',{'c':newcount})


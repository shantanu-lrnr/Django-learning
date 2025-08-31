from django.shortcuts import render
from django.http import HttpResponse
from django.views import View

# Create your views here.

def myview(request):
    return HttpResponse('<h1>Function based view</h1>')



#Class based view
class MyView(View):
    name = 'shantanu'
    def get(self,request):
        # return HttpResponse('<h1>Class based view -Get</h1>')
        return HttpResponse(self.name)
    
class MyViewChild(MyView):
    def get(self,request):
        return HttpResponse(self.name)


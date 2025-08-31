from typing import Any
from django.shortcuts import render,HttpResponseRedirect
from .forms import StudentRegistration
from .models import User
from django.views.generic.base import TemplateView,View,RedirectView

# Create your views here.


#this Class will add new item and show all items
class UserAddShowView(TemplateView):
    template_name = 'enroll/addandshow.html'
    def get_context_data(self, **kwargs: Any) -> dict[str, Any]:
        context = super().get_context_data(**kwargs)
        fm = StudentRegistration()
        student_data = User.objects.all()
        context['form'] = fm
        context['stu'] = student_data
        return context
    
    def post(self,request):
        fm = StudentRegistration(request.POST)
        if fm.is_valid():
            nm = fm.cleaned_data['name']
            em = fm.cleaned_data['email']
            pw = fm.cleaned_data['password']
            reg = User(name=nm,email=em,password=pw)
            reg.save()
        return HttpResponseRedirect('/')




#this Class will delete 

class DeleteUserDataView(RedirectView):
    url = '/'

    def get_redirect_url(self, *args: Any, **kwargs: Any) -> str | None:
        del_id = kwargs['id']
        User.objects.get(pk=del_id).delete()

        return super().get_redirect_url(*args, **kwargs)

# class DeleteView(View):
#     def post(self,request,id):
#         pi = User.objects.get(pk=id)
#         pi.delete()
#         return HttpResponseRedirect('/')

    
#this function  will update/Edit data

class UserUpdateView(View):
    # template = ''
    template = 'enroll/updatestudent.html'
    def get(self,request,id):
        pi = User.objects.get(pk=id)
        fm = StudentRegistration(instance=pi)
        return render(request,self.template,{'form':fm})
    
    def post(self,request,id):
        pi = User.objects.get(pk=id)
        fm = StudentRegistration(request.POST,instance=pi)
        if fm.is_valid():
            fm.save()
        return HttpResponseRedirect('/')

 





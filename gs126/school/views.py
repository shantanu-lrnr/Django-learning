from typing import Any
from django.http import HttpResponse, HttpResponseRedirect
from django.shortcuts import render
from django.views.generic.edit import FormView
from .forms import ContactForm
from django.views.generic.base import TemplateView
from django.contrib import messages
from .forms import StudentForm
from .models import Student


class ContactFormView(FormView):
    template_name = 'school/contact.html'
    form_class = ContactForm
    # success_url = '/thankyou/'
    initial={'name':'Sonam'}
    success_url = "/contact/"
    
    def form_valid(self, form):
        # print(form)
        print(form.cleaned_data['name'])
        print(form.cleaned_data['email'])
        print(form.cleaned_data['msg'])
        messages.success(self.request,'Your message has been sent !!!!!!')
        return super().form_valid(form)
    
    def form_invalid(self, form: Any) -> HttpResponse:
        # print(form)
        # you can pass any meassage here................
        return super().form_invalid(form)
    
    def get_context_data(self, **kwargs):
        context =  super().get_context_data(**kwargs)
        context["name"] = "shantanu"
        return context
    
    # def form_valid(self, form: Any) -> HttpResponse:
    #     # print(form)
    #     print(form.cleaned_data['name'])
    #     print(form.cleaned_data['email'])
    #     print(form.cleaned_data['msg'])
    #     return HttpResponseRedirect('/thankyou/') 
    
    # def form_valid(self, form: Any) -> HttpResponse:
    #     # print(form)
    #     print(form.cleaned_data['name'])
    #     print(form.cleaned_data['email'])
    #     print(form.cleaned_data['msg'])
    #     return HttpResponse('Form submitted successfully')

class ThanksTemplateView(TemplateView):
    template_name = 'school/thankyou.html'


class StudentFormView(FormView):
    template_name = 'school/register.html'
    form_class = StudentForm
    # success_url = '/thankyou/'
    

    def form_valid(self, form):
        name = form.cleaned_data['name']
        roll = form.cleaned_data['roll']
        city = form.cleaned_data['city']
        student = Student(name=name,roll=roll,city=city)
        student.save()
        messages.success(self.request,'Your message has been sent !!!!!!')
        # return super().form_valid(form)
        return HttpResponse("Your forms has been submitted!!")
    
    def form_invalid(self, form: Any) -> HttpResponse:

        # you can pass any meassage here................
        return super().form_invalid(form)

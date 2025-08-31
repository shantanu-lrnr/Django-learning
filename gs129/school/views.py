from django.shortcuts import render
from django.views.generic.edit import CreateView,UpdateView
from django.views.generic.base import TemplateView
from .models import Student
from django import forms

# Create your views here.



class StudentCreateView(CreateView):
    model = Student
    fields = '__all__'
    success_url = '/thanks/'

    def get_form(self):
        form = super().get_form()
        form.fields['password'].widget = forms.PasswordInput()
        return form

class ThanksTemplateView(TemplateView):
    template_name = 'school/thanks.html'

class StudentUpdateView(UpdateView):
    model = Student
    fields = '__all__'
    success_url = '/thanksupdate/'
    def get_form(self):
        form = super().get_form()
        form.fields['password'].widget = forms.PasswordInput()
        return form

class ThanksUpdateTemplateView(TemplateView):
    template_name = 'school/thanksupdate.html'


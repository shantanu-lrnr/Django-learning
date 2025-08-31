from django.shortcuts import render
from django.views.generic.edit import CreateView
from django.views.generic.base import TemplateView
from .forms import StudentForm
from .models import Student
from django import forms

# Create your views here.

# class StudentCreateView(CreateView):
#     model = Student
#     fields = '__all__'
#     success_url = '/thanks/'
    
#     def get_form(self):
#         form = super().get_form()
        
#         form.fields['name'].widget = forms.TextInput(attrs={'class':'class1'})

#         form.fields['email'].widget = forms.EmailInput(attrs={'class':'class1'})

#         form.fields['password'].widget = forms.PasswordInput(attrs={'class':'class1'})
#         return form
    

class StudentCreateView(CreateView):
    form_class = StudentForm
    template_name = 'school/register.html'
    # template_name = 'school/student_form.html'
    # success_url = '/thanks/' 
    
class ThanksTemplateView(TemplateView):
    template_name = 'school/thanks.html'

    
    

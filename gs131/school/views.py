from django.shortcuts import render
from django.views.generic.edit import CreateView,UpdateView,DeleteView
from django.views.generic.base import TemplateView
from .models import Student
from .forms import StudentForm
# Create your views here.


class StudentCreateView(CreateView):
    form_class = StudentForm
    template_name = 'school/student_form.html'
    success_url = '/thanks/'

class StudentUpdateView(UpdateView):
    model = Student
    form_class = StudentForm
    template_name = 'school/student_form.html'
    success_url = '/thanksupdate/'

class StudentDeleteView(DeleteView):
    model = Student
    success_url = '/create/'
    #For custom template define it here

    def get_context_data(self, **kwargs):
        print(super().get_context_data(**kwargs))
        return super().get_context_data(**kwargs)


class ThanksTemplateView(TemplateView):
    template_name = 'school/thanks.html'


class ThanksUpdateTemplateView(TemplateView):
    template_name = 'school/thanksupdate.html'


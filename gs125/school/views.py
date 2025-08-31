from typing import Any
from django.db.models.query import QuerySet
from django.shortcuts import render,HttpResponseRedirect,HttpResponse
from .models import Student
from django.views.generic.detail import DetailView
from django.views.generic.list import ListView

# Create your views here.

class StudentDetailView(DetailView):
    model = Student
    template_name = 'school/student.html'

    def get_context_data(self, **kwargs: Any) -> dict[str, Any]:
        context = super().get_context_data(**kwargs)
        # context['students'] = Student.objects.all()
        print(context)
        context['students'] = self.model.objects.all().order_by('name')
        print(context)
        return context


class StudentListView(ListView):
    model = Student


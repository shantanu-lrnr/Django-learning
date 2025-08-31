from typing import Any
from django.db.models.query import QuerySet
from django.shortcuts import render
from django.views.generic.list import ListView
from .models import Student

# Create your views here.


class StudentListView(ListView):
    model = Student
    template_name = 'school/student.html'
    context_object_name = 'students'

    def get_queryset(self) -> QuerySet[Any]:
        # return super().get_queryset().filter(course='python')
        return Student.objects.filter(course='python')
    
    def get_context_data(self, **kwargs: Any) -> dict[str, Any]:
        context = super().get_context_data(**kwargs)
        context['freshers'] = Student.objects.all().order_by('name')
        # print(context)
        return context
    
    # def get_template_names(self) -> list[str]:
    #     if self.request.COOKIES.get('user') == 'sonam':
    #         template_name = 'school/sonam.html'

    #     else:
    #         template_name = self.template_name
    #     return [template_name]
    
    # def get_template_names(self) -> list[str]:
    #     if self.request.user.is_superuser:
    #         template_name = 'school/superuser.html'
    #     elif self.request.user.is_staff:
    #         template_name = 'school/staff.html'
    #     else:
    #         template_name = self.template_name
    #     return [template_name]
    

    # def get_template_names(self) -> list[str]:
    #     if self.request.user.is_superuser:
    #         template_name = 'school/superuser.html'
    #     elif self.request.user.is_staff:
    #         template_name = 'school/staff.html'
    #     template = super().get_template_names()
    #     print(template)
    #     return template

    # def get_template_names(self) -> list[str]:
    #     if condition:
    #         return [""]
    #     return super().get_template_names()

    # def get_template_names(self) -> list[str]:
    #     template = super().get_template_names()
    #     print(template)
    #     return template
    



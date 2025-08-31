from django.shortcuts import render
from django.views.generic.base import TemplateView
from django.contrib.auth.decorators import login_required



# Create your views here.
# @login_required
# def profile(request):
#     return render(request,'registration/profile.html')


class ProfileTemplateView(TemplateView):
    template_name = 'registration/profile.html'

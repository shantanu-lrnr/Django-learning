from django.shortcuts import render
from django.contrib.auth.views import LoginView,LogoutView,PasswordChangeView,PasswordChangeDoneView
from .forms import LoginForm
from django.contrib.auth.decorators import login_required
from django.utils.decorators import method_decorator
from django.views.generic.base import TemplateView
# Create your views here.

class MyLoginView(LoginView):
    template_name='myapp/login.html'
    authentication_form=LoginForm

class MyLogoutView(LogoutView):
    template_name='myapp/logout.html'
    
@method_decorator(login_required(login_url='/login/'),name = 'dispatch')
class MyPasswordChangeView(PasswordChangeView):
    template_name='myapp/changepass.html'
    success_url = '/changepassdone/'

@method_decorator(login_required(login_url='/changepass/'),name = 'dispatch')
class MyPasswordChangeDoneView(PasswordChangeDoneView):
    template_name='myapp/changepassdone.html'

@method_decorator(login_required(login_url='/login/'),name = 'dispatch')
class DashboardTemplateView(TemplateView):
    template_name='myapp/dashboard.html'
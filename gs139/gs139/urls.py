"""
URL configuration for gs139 project.

The `urlpatterns` list routes URLs to views. For more information please see:
    https://docs.djangoproject.com/en/5.1/topics/http/urls/
Examples:
Function views
    1. Add an import:  from my_app import views
    2. Add a URL to urlpatterns:  path('', views.home, name='home')
Class-based views
    1. Add an import:  from other_app.views import Home
    2. Add a URL to urlpatterns:  path('', Home.as_view(), name='home')
Including another URLconf
    1. Import the include() function: from django.urls import include, path
    2. Add a URL to urlpatterns:  path('blog/', include('blog.urls'))
"""
from django.contrib import admin
from django.urls import path,include
from django.contrib.auth import views as auth_views
from django.views.generic.base import TemplateView
# from django.contrib.auth.decorators import login_required
from myapp.forms import LoginForm

urlpatterns = [
    path('admin/', admin.site.urls),
    path('',TemplateView.as_view(template_name='myapp/home.html'),name = 'home'), 

    path('login/',auth_views.LoginView.as_view(template_name='myapp/login.html',authentication_form=LoginForm) , name = 'login'), 

    # path('dashboard/',login_required(TemplateView.as_view(template_name='myapp/dashboard.html'),login_url='/lo gin/',redirect_field_name='new'),name='dashboard'), 
    path('dashboard/',TemplateView.as_view(template_name='myapp/dashboard.html'),name='dashboard'), 

    path('logout/',auth_views.LogoutView.as_view(template_name='myapp/logout.html'),name = 'logout'),

    path('changepass/',auth_views.PasswordChangeView.as_view(template_name='myapp/changepass.html',success_url = '/changepassdone/'),name = 'changepass'),

    path('changepassdone/',auth_views.PasswordChangeDoneView.as_view(template_name='myapp/changepassdone.html'),name = 'changepassdone'),

    # path('passwordreset/',auth_views.PasswordResetView.as_view(),name = 'passwordreset'),
    # path( "resetdone",auth_views.PasswordResetDoneView.as_view(),name='password_reset_done'),
    # path( "reset/<uidb64>/<token>/",auth_views.PasswordResetConfirmView.as_view(),name='password_reset_confirm'),
    # path( "reset/done/",auth_views.PasswordResetCompleteView.as_view(),name='password_reset_complete'),

]

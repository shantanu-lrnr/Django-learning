from django.contrib import admin
from django.urls import path
from school import views
from django.views.generic.base import TemplateView



urlpatterns = [
    path('admin/', admin.site.urls),
    path('',TemplateView.as_view(template_name='school/home.html'),name = 'home'),

    path('index/',views.TemplateView.as_view(template_name='school/index.html'),name = 'index'),

    path('about/',views.AboutTemplateView.as_view(),name = 'about'),

    # path('contact/',views.ContactTemplateView.as_view(),name = 'contact'),
    path('contact/',views.ContactTemplateView.as_view(extra_context={"course":"python"}),name = 'contact'),

    path('profile/<int:id>/',views.ProfileTemplateView.as_view(),name = 'contact'),


]

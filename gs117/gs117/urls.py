from django.contrib import admin
from django.urls import path
from school import views

urlpatterns = [
    path('admin/', admin.site.urls),
    path('',views.TemplateView.as_view(template_name='school/home.html'),name='home'),

    path('home/',views.RedirectView.as_view(url = '/'),name='home1'),
    # path('home/',views.RedirectView.as_view(url = '/something/'),name='home'),

    # path('index/',views.RedirectView.as_view(url = '/'),name='index'),
    path('index/',views.RedirectView.as_view(pattern_name='home1'),name='index'),

    path('newhome/',views.NewHomeRedirectView.as_view(),name='newhome'),
    

    # path('index/',views.GeekyShowsRedirectView.as_view(),name='index'),


    path('spacex/',views.RedirectView.as_view(url = 'https://www.spacex.com'),name='go-to-spacex'),

    # path('geekyshows/',views.RedirectView.as_view(url = 'https://www.geekyshows.com'),name='go-to-geekyshows'),

    path('geekyshows/',views.GeekyShowsRedirectView.as_view(),name='go-to-geekyshows'),

    # path('home/<int:pk>/',views.GeekRedirectView.as_view(),name='geek'),

    # path('<int:pk>/',views.TemplateView.as_view(template_name='school/home.html'),name='mindex'),

    # path('<int:pk>/',views.NameTemplateView.as_view(template_name='school/home.html'),name='mindex'),
    # path('new/',views.NameTemplateView.as_view(template_name='school/home.html'),name='mindex'),

    path('home/<slug:post>/',views.GeekRedirectView.as_view(),name='geek'),
    path('<slug:post>/',views.NameTemplateView.as_view(template_name='school/home.html'),name='mindex'),
]

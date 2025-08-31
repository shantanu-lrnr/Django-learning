from django.contrib import admin
from django.urls import path
from school import views

urlpatterns = [
    path('admin/', admin.site.urls),
    path('create/',views.StudentCreateView.as_view(),name = 'stucreate'),
    path('thanks/',views.ThanksTemplateView.as_view(),name = 'thankyou'),
    path('update/<int:pk>/',views.StudentUpdateView.as_view(),name = 'stuupdate'),
    path('thanksupdate/',views.ThanksUpdateTemplateView.as_view(),name = 'thankyouupdate'),
    path('delete/<int:pk>/',views.StudentDeleteView.as_view(),name = 'studelete'),
]

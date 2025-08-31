from django.urls import path
from . import views

urlpatterns = [
    path('django/',views.learn_django,name="course")
    # path('dj/',views.learn_django,name="djangocourse")
]



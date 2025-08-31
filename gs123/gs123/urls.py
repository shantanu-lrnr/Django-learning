from django.contrib import admin
from django.urls import path
from school import views

urlpatterns = [
    path('admin/', admin.site.urls),
    
    # path('student/<int:pk>/',views.StudentDetailView.as_view(template_name = 'school/student.html'),name='studentdetails')

    # path('student/<int:id>/',views.StudentDetailView.as_view(),name='studentdetails'),

    path('student/<int:geek>/',views.StudentDetailView.as_view(),name='studentdetails')

]

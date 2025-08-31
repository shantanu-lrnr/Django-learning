from django.contrib import admin
from django.urls import path
from blog import views

urlpatterns = [
    path('admin/', admin.site.urls),
    path('',views.PostView.as_view(),name='home'),
    path('posts/',views.PostListView.as_view(),name='home'),
]

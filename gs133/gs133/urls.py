from django.contrib import admin
from django.urls import path,include
from registration import views
# from django.contrib.auth.views import LogoutView

urlpatterns = [
    path('admin/', admin.site.urls),
    path('accounts/',include('django.contrib.auth.urls')),
    # path("accounts/logout/", views.LogoutView.as_view(), name="logout"),
    path('accounts/',include('registration.urls')),

]


from django.shortcuts import render
from django.contrib.auth.views import LogoutView as DefaultLogoutView

# Create your views here.

def profile(request):
    return render(request,'registration/profile.html')

class LogoutView(DefaultLogoutView):
    http_method_names = ['get', 'post', 'options'] 

    # def get(self, request, *args, **kwargs):
    #     print("GET request received for logout")
    #     return super().get(request, *args, **kwargs)

    def post(self, request, *args, **kwargs):
        print("POST request received for logout")
        return super().post(request, *args, **kwargs)


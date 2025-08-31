from django.shortcuts import render
from django.contrib.auth.views import LogoutView as DefaultLogoutView
from django.contrib.auth.decorators import login_required,permission_required
from django.contrib.admin.views.decorators import staff_member_required


# Create your views here.

@login_required
def profile(request):
    return render(request,'registration/profile.html')

@staff_member_required
def about(request):
    return render(request,'registration/about.html')
    
# @staff_member_required
# def about(request):
#     return render(request,'registration/about.html')


# @login_required
# def about(request):
#     return render(request,'registration/about.html')







# class LogoutView(DefaultLogoutView):
#     http_method_names = ['get', 'post', 'options'] 
#     template_name = 'registration/logged_out.html'

#     def get(self, request: HttpRequest, *args: Any, **kwargs: Any) -> HttpResponse:
#         logout(request)
#         # return HttpResponseRedirect('/accounts/login/')
#         return super().get(request, *args, **kwargs)
    


    
    




from typing import Any
from django.http import HttpRequest
from django.http.response import HttpResponse as HttpResponse
from django.shortcuts import render
from django.views.generic.base import TemplateView
from django.contrib.auth.decorators import login_required
from django.contrib.admin.views.decorators import staff_member_required
from django.contrib.admin.views.decorators import staff_member_required
from django.utils.decorators import method_decorator



@method_decorator(login_required,name='dispatch')
class ProfileTemplateView(TemplateView):
    template_name = 'registration/profile.html'

    # @method_decorator(login_required)
    # def dispatch(self, request: HttpRequest, *args: Any, **kwargs: Any) -> HttpResponse:
    #     return super().dispatch(request, *args, **kwargs)

@method_decorator(staff_member_required,name='dispatch')
class AboutTemplateView(TemplateView):
    template_name = 'registration/about.html'

    # @method_decorator(staff_member_required)
    # def dispatch(self, request: HttpRequest, *args: Any, **kwargs: Any) -> HttpResponse:
    #     return super().dispatch(request, *args, **kwargs)
    


# class ProfileTemplateView(TemplateView):
#     template_name = 'registration/profile.html'

#     # @method_decorator(staff_member_required(login_url='/accounts/login/'))
#     # @method_decorator(staff_member_required)
#     @method_decorator(login_required(login_url='/admin/login/'))
#     def dispatch(self, request: HttpRequest, *args: Any, **kwargs: Any) -> HttpResponse:
#         return super().dispatch(request, *args, **kwargs)

# class AboutTemplateView(TemplateView):
#     template_name = 'registration/about.html'

#     @method_decorator(staff_member_required)
#     def dispatch(self, request: HttpRequest, *args: Any, **kwargs: Any) -> HttpResponse:
#         return super().dispatch(request, *args, **kwargs)
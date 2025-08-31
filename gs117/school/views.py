from typing import Any
from django.shortcuts import render
from django.views.generic.base import RedirectView,TemplateView

# Create your views here.


class NewHomeRedirectView(RedirectView):
    url = '/'
    # url = "https://www.google.com"
    # pattern_name = "home"


class GeekyShowsRedirectView(RedirectView):
    # pattern_name = 'home'
    url = 'https://www.geekyshows.com'

    
class GeekRedirectView(RedirectView):
    # url = '/new/'
    pattern_name='mindex'
    permanent=True
    query_string =True

    def get_redirect_url(self, *args, **kwargs): 
        print(kwargs)
        # kwargs['pk'] = 100
        # kwargs["post"] = "space"
        print(args)
        print(self.request.path)
        return super().get_redirect_url(*args, **kwargs)

class NameTemplateView(TemplateView):
    def get_context_data(self, **kwargs: Any) -> dict[str, Any]:
        context = super().get_context_data(**kwargs)
        name = self.request.GET.get('name', None)
        print(name)
        if name:
            context['name'] = name  # Add 'name' to the context
        print(context)
        print(kwargs)
        return context


    
from typing import Any
from django.shortcuts import render
from django.views.generic.base import TemplateView

# Create your views here.



class AboutTemplateView(TemplateView):
    template_name = 'school/about.html'

class ContactTemplateView(TemplateView):
    template_name = 'school/contact.html'

    def get_context_data(self, **kwargs: Any) -> dict[str, Any]:
        context =  super().get_context_data(**kwargs)
        context['name'] = 'shantanu'
        context['roll'] = 101
        print(context['view'].template_name)
        print(context)
        print(kwargs)
        print(self.get_template_names())
        # print(self.render_to_response(context))
        # context = {'name':'shantanu','roll':101}
        return context
    
class ProfileTemplateView(TemplateView):
    template_name = 'school/profile.html'

    def get_context_data(self, **kwargs: Any) -> dict[str, Any]:
        context =  super().get_context_data(**kwargs)
        context['name'] = 'Learner'
        print(context)
        print(kwargs)
        print(self.get_template_names())
        print(self.content_type)
        print(self.response_class)


        print(self.render_to_response(context))
        # context = {'name':'shantanu','roll':101}
        # print(context)
    
        return context


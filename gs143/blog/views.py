from django.http import Http404
from django.shortcuts import render
from .models import Post
from django.core.paginator import Paginator
from django.views.generic import ListView,DetailView

# Create your views here.


class PostListView(ListView):
    model = Post
    template_name = 'blog/home.html'
    ordering=['id']
    paginate_by = 3
    paginate_orphans=1
    # context_object_name='stu'
    
    
        
    # def get_context_data(self, **kwargs):
    #     try:
    #         context = super(PostListView,self).get_context_data(**kwargs)
    #         # print(context)
    #         return context
    #     except Http404:
    #         self.kwargs['page'] = 1
    #         print(super(PostListView,self).get_context_data(**kwargs))
    #         return super(PostListView,self).get_context_data(**kwargs)
        

    def paginate_queryset(self, queryset, page_size):
        try:
            context = super(PostListView,self).paginate_queryset(queryset, page_size)
            print(context)
            return context
        except Http404:
            self.kwargs['page'] = 1
            return super(PostListView,self).paginate_queryset(queryset, page_size)
        
class PostDetailView(DetailView):
    model = Post
    template_name = 'blog/post.html'
       


    
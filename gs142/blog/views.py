from django.http import Http404
from django.shortcuts import render
from .models import Post
from django.core.paginator import Paginator
from django.views.generic import ListView,View

class PostView(View):
    def get(self,request):
        all_post = Post.objects.all().order_by('id')
        paginator = Paginator(object_list=all_post,per_page=3,orphans=1)
        page_number = request.GET.get('page')
        page_obj = paginator.get_page(page_number)

        return render(request,'blog/home.html',{'page_obj':page_obj})

class PostListView(ListView):
    model = Post
    template_name = 'blog/posts.html'
    ordering=['id']
    paginate_by = 3
    paginate_orphans=1
    context_object_name='posts'
           
    # def get_context_data(self, **kwargs):
    #     try:
    #         context = super(PostListView,self).get_context_data(**kwargs)
    #         print(context)
    #         return context
    #     except Http404:
    #         self.kwargs['page'] = 1
    #         print(self.kwargs)
    #         print(kwargs)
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
        
        
       


    
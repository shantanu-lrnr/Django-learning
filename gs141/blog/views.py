from django.shortcuts import render
from .models import Post
from django.core.paginator import Paginator

# Create your views here.


def home(request):
    all_post = Post.objects.all().order_by('id')
    paginator = Paginator(all_post,3,orphans=1)
    page_number = request.GET.get('page')
    page_obj = paginator.get_page(page_number)

    print(page_obj.object_list)
    print(page_obj.number)
    print(page_obj.paginator.count)
    print(page_obj.paginator.num_pages)
    print(page_obj.paginator.page_range)

    # print(page_obj.has_previous())

    # print(page_obj.has_next())

    # print(page_obj.has_other_pages())

    # print(page_obj.start_index())

    # print(page_obj.end_index())

    # print(page_obj.next_page_number())

    # print(page_obj.previous_page_number())

    # print('All_Post=',all_post)
    # print()

    # print('paginator=',paginator)
    # print()

    # print('Page_Number=',page_number)
    # print()

    # print('page_obj=',page_obj)
    # print(type(page_obj))
    # for i in page_obj:
    #     print(i)

    # print(dir(page_obj))

    return render(request,'blog/home.html',{'page_obj':page_obj})

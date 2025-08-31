from django.shortcuts import HttpResponse,render

class UnderConstructionMiddleware:
    def __init__(self,get_response) -> None:
        self.get_response = get_response

    def __call__(self,request):
        print('Call from middleware before view')
        # response = HttpResponse('Site under construction')
        response = render(request,'mysite/site.html')
        print('Call from middleware after view')
        return response

        
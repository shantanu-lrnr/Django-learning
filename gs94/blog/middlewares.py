from django.shortcuts import HttpResponse


class MyProcessMiddleware:
    def __init__(self,get_response):
        self.get_response = get_response

    def __call__(self,request):
        response = self.get_response(request)
        return response
    
    def process_view(self,request,*args,**kwargs):
        print('This is process view - before view')
        # return HttpResponse('This is befor view')
        return None

class MyExceptionMiddleware:
    def __init__(self,get_response):
        self.get_response = get_response

    def __call__(self,request):
        response = self.get_response(request)
        return response
    
    def process_exception(self,request,exception):
        print('Exception Occured')
        msg = exception
        class_name = msg.__class__.__name__
        print(class_name)
        print(msg)
        return HttpResponse(msg)


class MyTemplateResponseMiddleware:
    def __init__(self,get_response):
        self.get_response = get_response

    def __call__(self,request):
        response = self.get_response(request)
        return response
    
    def process_template_response(self,request,response):
        print('this is process template response from middleware')
        response.context_data['name'] = 'Karan' 
        response.template_name = 'blog/user.html'
        return response




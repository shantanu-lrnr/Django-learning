from django.shortcuts import HttpResponse


class BrotherMiddleware:
    def __init__(self,get_response):
        self.get_response = get_response
        print('One time Brother initialization')
    
    def __call__(self,request):
        print('this is brother before view')
        response = self.get_response(request)
        print("This is brother after view")
        return response
    
class FatherMiddleware:
    def __init__(self,get_response):
        self.get_response = get_response
        print('One time Father initialization')
    
    def __call__(self,request):
        print('this is Father before view')
        # response = self.get_response(request)
        response = HttpResponse('Nikal lo')
        print("This is Father after view")
        return response
    
class MummyMiddleware:
    def __init__(self,get_response):
        self.get_response = get_response
        print('One time mummy initialization')
    
    def __call__(self,request):
        print('this is mummy before view')
        response = self.get_response(request)
        print("This is mummy after view")
        return response
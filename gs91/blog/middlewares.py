def my_middleware(get_response):
    print('one time initialization')
    def my_function(request):
        print('this is before view',request.path)
        response = get_response(request)
        print('This is after view')
        return response
    return my_function
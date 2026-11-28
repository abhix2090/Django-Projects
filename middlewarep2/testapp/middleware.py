
class FirstMiddleware(object):
     def __init__(self,get_response):
         self.get_response=get_response

     def __call__(self,request):
         print('FirstMiddleware - pre-processing of request')
         response=self.get_response(request)
         print('This line printed by FirstMiddleware at post-processing of request')
         return response

class SecondMiddleware(object):
    def __init__(self,get_response):
        self.get_response=get_response

    def __call__(self,request):
        print('SecondMiddleware - preprocessing ')
        response=self.get_response(request)
        print('SecondMiddleware - postprocessing ')
        return response

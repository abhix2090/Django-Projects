from django.shortcuts import render
from django.http import HttpResponse
# Create your views here.
def cookies_view(request):
    request.session.set_test_cookie()
    return HttpResponse("<h1>This is h1 tab</h1>")

def check_cookie_view(request):
    #if request.session.test_cookie_worked():
        print('Cookies working successfully')
       # request.session.delete_test_cookie()
        return HttpResponse('<h1>Page found</h1>')
    

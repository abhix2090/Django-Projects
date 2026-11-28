from django.shortcuts import render

# Login View
def login(request):
    users = {
        'new': 'n123',
        'bgm': 'b125',
        'm4': 'm440'
    }

    uname = request.GET.get('uname')
    pwd = request.GET.get('pwd')

    if uname in users and users[uname] == pwd:
        response = render(
            request,
            "index.html",
            context={'uname': uname}
        )
        return response

    else:
        response = render(
            request,
            "login.html",
            context={'msg': 'invalid username or password'}
        )
        return response


# Home View
def home(request):
    response = render(request, "login.html")
    return response
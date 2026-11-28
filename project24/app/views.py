from django.shortcuts import render
from app.models import Users, Emails

# Create your views here.

def login_home(request):
    response = render(request, "logintp.html")
    return response


def login(request):
    uname = request.GET.get("uname")
    pwd = request.GET.get("pwd")
    try:
        if Users.objects.get(uname=uname, password=pwd):
            request.session['uname'] = uname
            request.session['pwd'] = pwd
            response = render(request, "inboxtp.html")
            return response
    except:
        response = render(request, "logintp.html", context={'msg': "Invalid username or password"})
        return response


def viewmails(request):
    qs = Emails.objects.filter(uname=request.session.get('uname'))

    if len(qs) > 0:
        print(qs[0].uname)

    response = render(request, "mailtp.html", context={'qs': qs})
    return response


def logout(request):
    session = list(request.session.items())
    print(session)

    if len(session) == 0:
        response = render(request, "logintp.html")
        return response
    else:
        if 'uname' in request.session:
            request.session.pop('uname')

        if 'pwd' in request.session:
            request.session.pop('pwd')

        response = render(request, "logintp.html")
        return response
from django.shortcuts import render
from app.forms import Registeration

# Create your views here.

def register_view(request):
    msg = ""

    if request.method == "POST":
        form = Registeration(request.POST)

        if form.is_valid():
            form.save()
            msg = "User created"
        else:
            return render(request, "r_t.html", {'form': form})

    else:
        form = Registeration()

    return render(request, "r_t.html", {
        'form': form,
        'msg': msg
    })
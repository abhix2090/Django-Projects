from django.shortcuts import render
from django.http import HttpResponse
from django.views.generic import CreateView,ListView
from app.models import Product
from app.forms import Productform

# Create your views here.

class Createproduct(CreateView):
    model=Product
    form_class=Productform
    success_url='/create_prod/'
    template_name="product.html"

class Listproduct(ListView):
    model=Product
    template_name="allproduct.html"
    context_object_name="prod"

class Listproduct1(ListView):
    model=Product
    template_name="allproduct.html"
    context_object_name="prod"

    def get_queryset(self):
        qs= super().get_queryset()
        qs=qs.filter(price__gte=5000)
        return qs
    
class Listproduct2(ListView):
    model=Product
    template_name="allproduct.html"
    context_object_name="prod"

    def get(self,request):
        self.p=int(request.GET.get("price"))
        return super().get(self.p)
    
    def get_queryset(self):
        qs= super().get_queryset()
        qs=qs.filter(price__gte=self.p)
        return qs
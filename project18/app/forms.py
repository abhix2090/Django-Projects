from django import forms
from app.models import Userregister

class UserregisterForm(forms.ModelForm):
    password=forms.CharField(max_length=20,widget=forms.PasswordInput())
    class Meta:
        model=Userregister
        fields="__all__"
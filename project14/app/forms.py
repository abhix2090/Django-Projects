from django import forms
from app.models import UserRegister

class Registeration(forms.ModelForm):
    class Meta:
        model=UserRegister
        fields="__all__"
from django import forms

class Regform(forms.Form):
    name=forms.CharField(max_length=20)
    uname=forms.CharField(max_length=20)
    password=forms.CharField(max_length=10, widget=forms.PasswordInput)
    repassword=forms.CharField(max_length=10, widget=forms.PasswordInput)

def clean_data(self):
    cleaned_data=super().clean()
    name=cleaned_data["name"]
    uname=cleaned_data["uname"]
    password=cleaned_data["password"]
    repassword=cleaned_data["repassword"]
    if not name.isalpha():
        raise forms.ValidationError(msg="Alphabets only")
    if password!=repassword:
        raise forms.ValidationError(msg="Re-enter Password")
    
    return cleaned_data
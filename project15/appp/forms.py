from django import forms

def name(name):
    if name.isalpha():
        return name
    raise forms.ValidationError(message="name should be alphabats onlly")

def course(course):
    if course in ["python","oracle","java","c"]:
        return course
    raise forms.ValidationError("Select Valid Courses")

class Student(forms.Form):
    sno=forms.IntegerField(label="Student Number",required=True,help_text="Enter Digits only")
    name=forms.CharField(max_length=20,label="Student Name",required=True,help_text="Enter Alphabets Only",validators=[name])
    course=forms.CharField(max_length=20,label="Student Course",required=True,help_text="Course must be Python, Oracle, Java, C",validators=[course])

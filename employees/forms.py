from django import forms

class EmployeeForm(forms.Form):

    name = forms.CharField(max_length=100)

    email = forms.EmailField()

    department = forms.CharField(max_length=100)

    salary = forms.IntegerField()
    

# create view
from django import forms

class EmployeeForm(forms.Form):

    username = forms.CharField(
        max_length=100,
        label="Employee Name"
    )

    email = forms.EmailField()

    employee_code = forms.CharField(
        max_length=20
    )

    department = forms.CharField(
        max_length=100
    )
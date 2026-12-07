from django.shortcuts import render
from django.views import View



# function based view
def welcome(request):

    context = {
        'name': 'Swapnali',
        'role': 'Python Developer',
        'experience': '2.6 Years',
        'message': 'Welcome to Django Learning!!!!!!!!!',
    }

    return render(request, 'welcome.html', context)

# Class Based View
class WelcomeCBV(View):

    def get(self, request):

        context = {
            'name': 'Swapnali',
            'role': 'Python Developer',
            'message': 'Welcome using Class Based View'
        }

        return render(request, 'cbv_welcome.html', context)
    


# form view
from django.views.generic.edit import FormView
from django.urls import reverse_lazy
from .forms import EmployeeForm


class EmployeeCreateView(FormView):

    template_name = 'employee_form.html'

    form_class = EmployeeForm

    success_url = reverse_lazy('employee_create')

    def form_valid(self, form):

        username = form.cleaned_data['username']
        email = form.cleaned_data['email']
        department = form.cleaned_data['department']
        salary = form.cleaned_data['salary']

        print("Employee Created Successfully")
        print(username, email, department, salary)

        return super().form_valid(form)
    
    
# create views


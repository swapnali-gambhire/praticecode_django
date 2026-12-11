from django.shortcuts import render, redirect
from .forms import EmployeeForm
from .models import Employee
from django.views.generic import ListView, DetailView, RedirectView



from django.shortcuts import render


############## views in django############

# simple function based view
def hello(request):
    return render(request, 'hello.html')

# funstion based view with get and post
from django.shortcuts import render

def contact(request):
    if request.method == 'POST':
        name = request.POST.get('name')
        return render(request, 'thanks.html', {'name': name})
    return render(request, 'contact.html')


# from django.shortcuts import render
from django.views import View

class ContactView(View):
    def get(self, request):
        return render(request, 'contact.html')

    def post(self, request):
        name = request.POST.get('name')
        return render(request, 'thanks.html', {'name': name})


#TemplateView
from django.views.generic import TemplateView

class AboutView(TemplateView):
    template_name = 'about.html'
    
# list view
class EmployeeListView(ListView):
    model = Employee
    template_name = 'all_employees.html'
    context_object_name = 'employees'
    ordering = ['name']
    paginate_by = 5
    

# details view
from django.views.generic import DetailView

class EmployeeDetailView(DetailView):
    model = Employee
    template_name = 'employee_detail.html'
    context_object_name = 'employee'
    
# RedirectView
from django.views.generic import RedirectView

# Simple redirect to a named URL
class HomeRedirectView(RedirectView):
    pattern_name = 'all_employees'   # URL name to redirect to
    permanent = False                # False = 302, True = 301
    
# CRUD views
from django.urls import reverse_lazy
from django.views.generic import CreateView, UpdateView, DeleteView

# CREATE
class EmployeeCreateView(CreateView):
    model = Employee
    form_class = EmployeeForm
    template_name = 'employee_form.html'
    success_url = reverse_lazy('all_employees')

# UPDATE
class EmployeeUpdateView(UpdateView):
    model = Employee
    form_class = EmployeeForm
    template_name = 'employee_form.html'
    success_url = reverse_lazy('all_employees')

# DELETE
class EmployeeDeleteView(DeleteView):
    model = Employee
    template_name = 'employee_confirm_delete.html'
    success_url = reverse_lazy('all_employees')

# ############## ORM ###########



# CREATE - Insert new employee
def employee_create(request):

    if request.method == 'POST':

        Employee.objects.create(
            full_name=request.POST.get('name'),
            email=request.POST.get('email'),
            age=request.POST.get('age'),
            department=request.POST.get('department'),
            salary=request.POST.get('salary')
        )

        return redirect('employee_create')

    return render(request, 'employee_create.html')

# employee update

def employee_update(request, id):

    employee = Employee.objects.get(id=id)

    if request.method == 'POST':

        employee.full_name = request.POST.get('name')
        employee.email = request.POST.get('email')
        employee.age = request.POST.get('age')
        employee.department = request.POST.get('department')
        employee.salary = request.POST.get('salary')

        employee.save()

        return redirect('employee_update',id=id)

    return render(request, 'employee_update.html', {
        'employee': employee
    })
    
# read all
def employee_list(request):

    employees = Employee.objects.all()

    return render(request, 'employee_list.html', {
        'employees': employees
    })
# delete employee
def employee_delete(request, id):

    employee = Employee.objects.get(id=id)

    if request.method == 'POST':

        employee.delete()

        return render(request, 'employee_delete.html', {
            'message': 'Employee deleted successfully!'
        })

    return render(request, 'employee_delete.html', {
        'employee': employee
    })

#     form = EmployeeForm(request.POST or None)
#     if request.method == 'POST':
#         form = EmployeeForm(request.POST)

#         if form.is_valid():
#             form.save()
#             return redirect('employee_list')

#     else:
#         form = EmployeeForm()

#     return render(request, 'welcome.html', {'form': form})

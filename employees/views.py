from django.shortcuts import render, redirect
from .forms import EmployeeForm

def employee_create(request):

    if request.method == 'POST':
        form = EmployeeForm(request.POST)

        if form.is_valid():
            form.save()
            return redirect('welcome')

    else:
        form = EmployeeForm()

    return render(request, 'welcome.html', {'form': form})
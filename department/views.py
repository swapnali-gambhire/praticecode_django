from .models import Department, DepartmentManager
from django.shortcuts import render

def department_manager(request):

    dept = Department.objects.create(
        department_name="Python",
        department_code="PY01",
        location="Pune",
        description="Python Development"
    )

    manager = DepartmentManager.objects.create(
        manager_name="Swapnali",
        email="swapnali@gmail.com",
        department=dept
    )

    context = {
        'dept': dept,
        'manager': manager,
        'department_manager': dept.manager,
        'manager_department': manager.department
    }

    return render(request, 'department_manager.html', context)


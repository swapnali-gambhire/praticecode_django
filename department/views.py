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


##### one to many ####

from .models import Department, DepartmentManager, DepartmentEmployee
from django.shortcuts import render

def department_employee(request):

    # Get existing department
    dept = Department.objects.get(
        department_code="PY01"
    )

    # Create first employee
    emp1 = DepartmentEmployee.objects.create(
        employee_name="Rahul",
        email="rahul@gmail.com",
        age=25,
        department=dept
    )

    # Create second employee
    emp2 = DepartmentEmployee.objects.create(
        employee_name="Priya",
        email="priya@gmail.com",
        age=26,
        department=dept
    )

    # Get all employees of department
    employees = dept.employees.all()

    # Get department of employee
    employee_department = emp1.department

    context = {
        'dept': dept,
        'employees': employees,
        'employee_department': employee_department
    }

    return render(
        request,
        'department_employee.html',
        context
    )
    
#### many to many ######

from .models import Department, Project
from django.shortcuts import render

def department_projects(request):

    # Get existing departments
    python_dept = Department.objects.get(
        department_code="PY01"
    )

    java_dept = Department.objects.get(
        department_code="JV01"
    )

    # Create project
    project = Project.objects.create(
        project_name="HR Management",
        project_description="Employee Management System"
    )

    # Assign multiple departments to project
    project.departments.add(
        python_dept,
        java_dept
    )

    # Get all departments of project
    departments = project.departments.all()

    # Get all projects of Python department
    python_projects = python_dept.projects.all()

    context = {
        'project': project,
        'departments': departments,
        'python_projects': python_projects
    }

    return render(
        request,
        'department_projects.html',
        context
    )



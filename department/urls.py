from django.urls import path
from . import views

urlpatterns = [
    path(
        'manager/',
        views.department_manager,
        name='department_manager'
    ),
     path(
        'employees/',
        views.department_employee,
        name='department_employee'
    ),
    path(
        'projects/',
        views.department_projects,
        name='department_projects'
    ),
]
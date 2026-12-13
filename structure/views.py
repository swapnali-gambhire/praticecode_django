from django.shortcuts import render
from .models import Department, Designation, Role, Permission


def department_list(request):
    departments = Department.objects.prefetch_related("designations")
    return render(request, "departments.html", {"departments": departments})


def designation_list(request):
    designations = Designation.objects.select_related("department")
    return render(request, "designations.html", {"designations": designations})


def role_list(request):
    roles = Role.objects.all()
    return render(request, "roles.html", {"roles": roles})


def permission_list(request):
    grouped = {}
    for p in Permission.objects.all():
        grouped.setdefault(p.get_module_display(), []).append(p.get_action_display())
    return render(request, "permissions.html", {"grouped": grouped})
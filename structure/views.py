from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.decorators import login_required
from django.core.exceptions import PermissionDenied
from .models import Department, Designation, Role, Permission


def get_perms(user):
    """Returns a list like ['department.create', 'employee.view']"""
    if user.is_superuser:
        return [str(p) for p in Permission.objects.all()]
    if hasattr(user, "employee") and user.employee.role:
        return [str(p) for p in user.employee.role.permissions.all()]
    return []


def check(user, code):
    if code not in get_perms(user):
        raise PermissionDenied


@login_required
def departments(request):
    if request.method == "POST":
        op = request.POST.get("op")
        if op == "create":
            check(request.user, "department.create")
            Department.objects.create(name=request.POST["name"])
        elif op == "update":
            check(request.user, "department.update")
            d = get_object_or_404(Department, id=request.POST["id"])
            d.name = request.POST["name"]
            d.save()
        elif op == "delete":
            check(request.user, "department.delete")
            get_object_or_404(Department, id=request.POST["id"]).delete()
        return redirect("departments")

    return render(request, "departments.html", {
        "departments": Department.objects.all(),
        "perms_list": get_perms(request.user),
    })


@login_required
def designations(request):
    if request.method == "POST":
        op = request.POST.get("op")
        if op == "create":
            check(request.user, "designation.create")
            Designation.objects.create(
                department_id=request.POST["department"], name=request.POST["name"]
            )
        elif op == "update":
            check(request.user, "designation.update")
            d = get_object_or_404(Designation, id=request.POST["id"])
            d.name = request.POST["name"]
            d.save()
        return redirect("designations")

    return render(request, "designations.html", {
        "designations": Designation.objects.select_related("department"),
        "departments": Department.objects.all(),
        "perms_list": get_perms(request.user),
    })


@login_required
def roles(request):
    return render(request, "roles.html", {
        "roles": Role.objects.prefetch_related("permissions"),
        "perms_list": get_perms(request.user),
    })


@login_required
def permissions(request):
    if request.method == "POST":
        if not request.user.is_superuser:
            raise PermissionDenied
        role = get_object_or_404(Role, id=request.POST["role"])
        role.permissions.set(request.POST.getlist("perm"))
        return redirect("permissions")

    return render(request, "permissions.html", {
        "roles": Role.objects.prefetch_related("permissions"),
        "all_perms": Permission.objects.all(),
        "perms_list": get_perms(request.user),
    })
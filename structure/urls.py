from django.urls import path
from . import views

app_name = "structure"

urlpatterns = [
    path("departments/", views.department_list, name="departments"),
    path("designations/", views.designation_list, name="designations"),
    path("roles/", views.role_list, name="roles"),
    path("permissions/", views.permission_list, name="permissions"),
]
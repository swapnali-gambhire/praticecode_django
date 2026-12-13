from django.urls import path
from . import views

urlpatterns = [
    path("", views.departments, name="departments"),
    path("designations/", views.designations, name="designations"),
    path("roles/", views.roles, name="roles"),
    path("permissions/", views.permissions, name="permissions"),
]
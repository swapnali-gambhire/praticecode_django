from django.urls import path
from . import views

urlpatterns = [
    path(
        'manager/',
        views.department_manager,
        name='department_manager'
    ),
]
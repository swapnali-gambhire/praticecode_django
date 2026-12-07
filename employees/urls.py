from django.urls import path
from . import views
from .views import employee_create

urlpatterns = [
    
   
    path(
        '',
        views.employee_create,
        name='employee_create'
    )
]
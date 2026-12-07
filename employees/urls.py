from django.urls import path
from . import views
from .views import EmployeeCreateView

urlpatterns = [
    path('', views.welcome, name='welcome'),
    path('cbv/', views.WelcomeCBV.as_view(), name='cbv_welcome'),
    path(
        'employee/create/',
        views.EmployeeCreateView.as_view(),
        name='employee_create'
    )
]
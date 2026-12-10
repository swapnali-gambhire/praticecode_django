from django.urls import path
from . import views



urlpatterns = [
    
    path('hello/', views.hello, name='hello'),
    path('contact/', views.contact, name='contact'),
    path('contact/', views.ContactView.as_view(), name='contact'),
    path('about/', views.AboutView.as_view(), name='about'),
    path('employees/', views.EmployeeListView.as_view(), name='all_employees'),
    path('employees/<int:pk>/', views.EmployeeDetailView.as_view(), name='employee_detail'),
    path('', views.HomeRedirectView.as_view(), name='home'),
    # path( 
    #     '',
    #     views.employee_create,
    #     name='employee_create'
    # ),
    # path('employee/list/', views.employee_list, name='employee_list'),
]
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
    path('employees/add/', views.EmployeeCreateView.as_view(), name='employee_create_orm'),
    path('employees/<int:pk>/edit/', views.EmployeeUpdateView.as_view(), name='employee_update'),
    path('employees/<int:pk>/delete/', views.EmployeeDeleteView.as_view(), name='employee_delete'),
    
    ### orm queries
    path('employee/create/', views.employee_create, name='employee_create'),
    path('employee/update/<int:id>/', views.employee_update, name='employee_update'),
    path('employee/list/', views.employee_list, name='employee_list'),
    path('employee/delete/<int:id>/', views.employee_delete, name='employee_delete'),
        # path( 
    #     '',
    #     views.employee_create,
    #     name='employee_create'
    # ),
    # path('employee/list/', views.employee_list, name='employee_list'),
]
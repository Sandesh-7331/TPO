from django.urls import path
from . import views

urlpatterns = [
    path('employee/', views.employee_list, name='employee_list'),
    path('employee/add/', views.add_employee, name='add_employee'),
    path('employee/<int:pk>/', views.employee_details, name='employee_details'),

    # Keep your working department routes
    path('departments/', views.department_list, name='department_list'),
    path('departments/add/', views.add_department, name='add_department'),
]
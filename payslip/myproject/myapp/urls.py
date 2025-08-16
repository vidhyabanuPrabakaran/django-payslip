from django.urls import path
from . import views

urlpatterns = [
    path("", views.login_view, name="login"),
    path("overview/", views.overview, name="overview"),

    path("payroll/", views.payroll_create, name="payroll_create"),
    path("payroll/list/", views.payroll_list, name="payroll_list"),

    path("payslip/", views.payslip_list, name="payslip"),
    path("payslip/<int:pk>/", views.payslip_detail, name="payslip_detail"),

    # APIs
    path("api/employee/<int:pk>/", views.api_employee_basic, name="api_employee_basic"),
]

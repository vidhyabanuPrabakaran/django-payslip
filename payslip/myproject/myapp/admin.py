from django.contrib import admin
from .models import Employee, Payroll, Payslip

@admin.register(Employee)
class EmployeeAdmin(admin.ModelAdmin):
    list_display = ("id","name","designation","basic_salary","photo")
    search_fields = ("name","designation")

@admin.register(Payroll)
class PayrollAdmin(admin.ModelAdmin):
    list_display = ("id","employee","month","year","basic_salary_at_run","addons","other_deductions","gross_pay","net_pay")
    list_filter = ("year","month","employee")
    readonly_fields = ("basic_salary_at_run","per_day_salary","leave_deduction","gross_pay","net_pay")

@admin.register(Payslip)
class PayslipAdmin(admin.ModelAdmin):
    list_display = ("id","payroll","generated_on")

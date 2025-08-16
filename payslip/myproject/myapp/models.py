from django.db import models
import calendar
from decimal import Decimal

class Employee(models.Model):
    name = models.CharField(max_length=100)
    designation = models.CharField(max_length=100, blank=True)
    photo = models.ImageField(upload_to="employees/", blank=True, null=True)
    basic_salary = models.DecimalField(max_digits=12, decimal_places=2, default=0)  # Source of truth

    def __str__(self):
        return self.name


class Payroll(models.Model):
    employee = models.ForeignKey('Employee', on_delete=models.CASCADE, related_name="payrolls")
    month = models.PositiveSmallIntegerField()  # stores 1–12
 # store as number 1-12 (better than CharField)
    created_at = models.DateTimeField(auto_now_add=True, null=True, blank=True)
    year = models.PositiveSmallIntegerField(default=2025)
    working_days = models.PositiveSmallIntegerField(default=30)

    # Inputs
    leave_days = models.PositiveSmallIntegerField(default=0)
    addons = models.DecimalField(max_digits=12, decimal_places=2, default=0)
    other_deductions = models.DecimalField(max_digits=12, decimal_places=2, default=0)

    # Derived
    basic_salary_at_run = models.DecimalField(max_digits=12, decimal_places=2, default=0)
    per_day_salary = models.DecimalField(max_digits=12, decimal_places=2, default=0)
    leave_deduction = models.DecimalField(max_digits=12, decimal_places=2, default=0)
    gross_pay = models.DecimalField(max_digits=12, decimal_places=2, default=0)
    net_pay = models.DecimalField(max_digits=12, decimal_places=2, default=0)

    class Meta:
        unique_together = ('employee', 'month', 'year')

    def __str__(self):
        return f"{self.employee.name} - {self.get_month_display()}/{self.year}"

    def get_month_display(self):
        """Returns the full month name (e.g., January) for the stored month number."""
        if 1 <= self.month <= 12:
            return calendar.month_name[self.month]
        return f"Invalid month: {self.month}"

    

def calculate(self):
    # Always ensure we use Decimal consistently
    basic = Decimal(self.employee.basic_salary or 0)
    wd = Decimal(self.working_days or 30)
    leave_days = Decimal(self.leave_days or 0)
    addons = Decimal(self.addons or 0)
    deductions = Decimal(self.other_deductions or 0)

    per_day = (basic / wd) if wd > 0 else Decimal('0')
    leave_ded = per_day * leave_days
    gross = basic + addons
    net = gross - (leave_ded + deductions)

    # Assign back
    self.basic_salary_at_run = basic
    self.per_day_salary = per_day
    self.leave_deduction = leave_ded
    self.gross_pay = gross
    self.net_pay = net

    def save(self, *args, **kwargs):
        self.calculate()
        super().save(*args, **kwargs)


class Payslip(models.Model):
    payroll = models.OneToOneField(Payroll, on_delete=models.CASCADE, related_name="payslip")
    generated_on = models.DateField(auto_now_add=True)
    notes = models.TextField(blank=True)

    def __str__(self):
        return f"Payslip: {self.payroll.employee.name} ({self.payroll.month}/{self.payroll.year})"

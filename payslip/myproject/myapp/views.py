from django.shortcuts import render, redirect, get_object_or_404
from django.http import JsonResponse, HttpResponseBadRequest
from .models import Employee, Payroll, Payslip
from django.db.models import Count
from django.db.models.functions import ExtractMonth, ExtractYear


def login_view(request):
    if request.method == "POST":
        return redirect("overview")
    return render(request, "login.html")

def overview(request):
    # Group payrolls by month & year
    data = (
        Payroll.objects
        .values("month", "year")
        .annotate(total_employees=Count("employee"))
        .order_by("-year", "-month")
    )

    return render(request, "overview.html", {"payroll_data": data})

# Run payroll page (create/update for given month/year)
def payroll_create(request):
    employees = Employee.objects.all()
    if request.method == "POST":
        try:
            emp_id = int(request.POST.get("employee"))
            month = request.POST.get("month") 
            year = int(request.POST.get("year"))
            working_days = int(request.POST.get("working_days", 30))
            leave_days = int(request.POST.get("leave_days", 0))
            addons = float(request.POST.get("addons", 0))
            other_deductions = float(request.POST.get("other_deductions", 0))
        except (TypeError, ValueError):
            return HttpResponseBadRequest("Invalid inputs")

        employee = get_object_or_404(Employee, pk=emp_id)
        payroll, created = Payroll.objects.get_or_create(
            employee=employee, month=month, year=year,
            defaults=dict(working_days=working_days, leave_days=leave_days, addons=addons, other_deductions=other_deductions)
        )
        if not created:
            payroll.working_days = working_days
            payroll.leave_days = leave_days
            payroll.addons = addons
            payroll.other_deductions = other_deductions
        payroll.save()
        Payslip.objects.get_or_create(payroll=payroll)
        return redirect('payslip_detail', pk=payroll.pk)

    return render(request, "payroll.html", {"employees": employees})

def payroll_list(request):
    payrolls = Payroll.objects.select_related("employee").all().order_by("-created_at")
    return render(request, "payroll_list.html", {"payrolls": payrolls})

def payslip_list(request):
    payslips = Payslip.objects.select_related("payroll","payroll__employee").all().order_by("-generated_on")
    return render(request, "payslip.html", {"payslips": payslips})

def payslip_detail(request, pk):
    payroll = get_object_or_404(Payroll.objects.select_related("employee"), pk=pk)
    return render(request, "payslip_detail.html", {"p": payroll})

# APIs
def api_employee_basic(request, pk):
    emp = get_object_or_404(Employee, pk=pk)
    return JsonResponse({
        "id": emp.id,
        "name": emp.name,
        "designation": emp.designation,
        "basic_salary": float(emp.basic_salary),
    })

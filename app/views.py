from django.shortcuts import render,redirect
from app.models import Employee
from .forms import EmployeeForm
# Create your views here.
def home(request):
    employees = Employee.objects.all().order_by('id')

    unique_employees = []
    seen_names = set()

    for emp in employees:
        full_name = (emp.firstname + " " + emp.last_name).strip().lower()

        if full_name not in seen_names:
            seen_names.add(full_name)
            unique_employees.append(emp)

    return render(request, 'app/home.html',
                  {'employees': unique_employees})
def detail(request,id):
    employee=Employee.objects.get(id=id)
    return render(request,'app/employee_detail.html',{'employee':employee})


def add_employee(request):
    if request.method == 'POST':
        form=EmployeeForm(request.POST,request.FILES)
        if form.is_valid():
            form.save()
            return redirect('employee_success')
        
        else:
            print(form.error)
    else:
         form=EmployeeForm()
    return render(request,'app/add_employee.html',{'form':form})


def success_view(request):
    return render(request,'app/success.html')
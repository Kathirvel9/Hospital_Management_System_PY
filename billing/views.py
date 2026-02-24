from django.shortcuts import render, redirect, get_object_or_404
from .models import Bill
from patients.models import Patient
from appointments.models import Appointments


# LIST
def bill_list(request):
    bills = Bill.objects.all().order_by('-id')
    return render(request, "billing/list.html", {"bills": bills})

def bill_create(request):

    if request.method == "POST":

        appointment_id = request.POST.get("appointment")

        # check duplicate bill
        if Bill.objects.filter(appointments_id=appointment_id).exists():

            return render(request, "billing/create.html", {
                "patients": Patient.objects.all(),
                "appointments": Appointments.objects.all(),
                "error": "Bill already exists for this appointment"
            })

        Bill.objects.create(
            patient_id=request.POST.get("patient"),
            appointments_id=appointment_id,
            amount=request.POST.get("amount"),
            paid=True if request.POST.get("paid") else False
        )

        # THIS MUST RUN
        return redirect('bill_list')

    return render(request, "billing/create.html", {
        "patients": Patient.objects.all(),
        "appointments": Appointments.objects.all()
    })

# DELETE
def bill_delete(request, id):
    bill = get_object_or_404(Bill, id=id)
    bill.delete()
    return redirect('bill_list')
from django.shortcuts import render, redirect
from .models import Bill
from patients.models import Patient
from appointments.models import Appointments


def bill_list(request):
    data = Bill.objects.all()
    return render(request, "billing/list.html", {"data": data})


def bill_create(request):

    patients = Patient.objects.all()
    appointments = Appointments.objects.all()

    if request.method == "POST":

        patient_id = request.POST.get("patient")
        appointment_id = request.POST.get("appointment")
        amount = request.POST.get("amount")
        paid = request.POST.get("paid") == "on"

        Bill.objects.create(
            patient_id=patient_id,
            appointments_id=appointment_id,
            amount=amount,
            paid=paid
        )

        return redirect("/billing/")

    return render(request, "billing/create.html", {
        "patients": patients,
        "appointments": appointments
    })
    


def bill_delete(request, id):
    Bill.objects.get(id=id).delete()
    return redirect("/billing/")
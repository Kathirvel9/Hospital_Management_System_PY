from django.shortcuts import render, redirect, get_object_or_404
from .models import Appointments
from doctors.models import Doctor
from patients.models import Patient


# LIST
def appointment_list(request):
    appointments = Appointments.objects.all().order_by('-id')
    return render(request, 'appointments/list.html', {
        'appointments': appointments
    })


# CREATE
def appointment_create(request):

    if request.method == "POST":

        Appointments.objects.create(
            patient_id=request.POST.get('patient'),
            doctor_id=request.POST.get('doctor'),
            appointment_time=request.POST.get('appointment_time'),
            status=request.POST.get('status')
        )

        return redirect('appointment_list')

    return render(request, 'appointments/create.html', {
        'patients': Patient.objects.all(),
        'doctors': Doctor.objects.all()
    })


# DELETE
def appointment_delete(request, id):
    obj = get_object_or_404(Appointments, id=id)
    obj.delete()
    return redirect('appointment_list')
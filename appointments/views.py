from django.shortcuts import render, redirect
from .models import Appointments
from doctors.models import Doctor
from patients.models import Patient


def appointment_list(request):

    data = Appointments.objects.select_related(
        'doctor__user', 'patient__user'
    )

    return render(request, 'appointments/list.html', {'data': data})


def appointment_create(request):

    doctors = Doctor.objects.all()
    patients = Patient.objects.all()

    if request.method == "POST":

        doctor = request.POST.get('doctor')
        patient = request.POST.get('patient')
        time = request.POST.get('time')
        status = request.POST.get('status')

        Appointments.objects.create(
            doctor_id=doctor,
            patient_id=patient,
            appointment_time=time,
            status=status
        )

        return redirect('/appointments/')

    return render(request, 'appointments/create.html', {
        'doctors': doctors,
        'patients': patients
    })


def appointment_delete(request, id):

    Appointments.objects.get(id=id).delete()
    return redirect('/appointments/')
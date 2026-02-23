from django.shortcuts import render, redirect
from .models import Patient
from django.contrib.auth import get_user_model

User = get_user_model()


# =====================
# LIST PATIENTS
# =====================
def patient_list(request):
    patients = Patient.objects.all()
    return render(request, 'patients/list.html', {'patients': patients})


# =====================
# CREATE PATIENT
# =====================
def patient_create(request):

    if request.method == "POST":

        username = request.POST.get('username')
        dob = request.POST.get('dob')
        phone = request.POST.get('phone')
        address = request.POST.get('address')

        # create custom user safely
        user = User.objects.create_user(
            username=username,
            password="test123"
        )

        Patient.objects.create(
            user=user,
            date_of_birth=dob,
            phone=phone,
            address=address
        )

        return redirect('patient_list')

    return render(request, 'patients/create.html')


# =====================
# DELETE PATIENT
# =====================
def patient_delete(request, id):
    patient = Patient.objects.get(id=id)
    patient.user.delete()   # delete linked user also
    patient.delete()
    return redirect('patient_list')
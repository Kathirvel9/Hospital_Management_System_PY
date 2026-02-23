from django.shortcuts import render,redirect,get_object_or_404
from .models import Doctor
from django.contrib.auth.decorators import login_required


def doctor_list(request):

    doctors = Doctor.objects.all()

    return render(request,'doctors/list.html',{'doctors':doctors})



def doctor_detail(request,id):

    doctor = get_object_or_404(Doctor,id=id)

    return render(request,'doctors/detail.html',{'doctor':doctor})
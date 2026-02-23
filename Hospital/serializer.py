from rest_framework import serializers

from account.models import User
from doctors.models import Doctor
from patients.models import Patient
from appointments.models import Appointment
from billing.models import Bill

class UserSerializer(serializers.ModelSerializer):

    class Meta:
        model = User
        fields = ['id','username','role','email']

class DoctorSerializer(serializers.ModelSerializer):

    user = UserSerializer(read_only=True)

    class Meta:
        model = Doctor
        fields = '__all__'




class PatientSerializer(serializers.ModelSerializer):

    user = UserSerializer(read_only=True)

    class Meta:
        model = Patient
        fields = '__all__'

class AppointmentSerializer(serializers.ModelSerializer):

    doctor_name = serializers.CharField(source="doctor.user.username", read_only=True)
    patient_name = serializers.CharField(source="patient.user.username", read_only=True)

    class Meta:
        model = Appointment
        fields = '__all__'


class BillSerializer(serializers.ModelSerializer):

    patient_name = serializers.CharField(source="patient.user.username", read_only=True)

    class Meta:
        model = Bill
        fields = '__all__'


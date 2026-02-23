from django.db import models
from appointments.models import *


# Create your models here.
class Bill(models.Model):
    patient = models.ForeignKey('patients.Patient',on_delete=models.CASCADE)
    appointments = models.OneToOneField('appointments.Appointments',on_delete=models.CASCADE)
    amount = models.DecimalField(max_digits=10,decimal_places=2)
    paid = models.BooleanField(default=False)
    created_at = models.DateTimeField(auto_now_add=True)

    


from django.db import models

# Create your models here.
class Appointments(models.Model):
    doctor = models.ForeignKey('doctors.Doctor',on_delete=models.CASCADE)
    patient = models.ForeignKey('patients.Patient',on_delete=models.CASCADE)
    appointment_time = models.DateTimeField()

    STATUS = (
        ('pending','Pending'),
        ('confirmed','Confirmed'),
        ('completed','Completed'),
        ('cancelled','Cancelled'),
    )
    status = models.CharField(max_length=20,choices=STATUS)
from django.conf import settings
from django.db import models
class Patient(models.Model):
    user = models.OneToOneField(settings.AUTH_USER_MODEL,on_delete=models.CASCADE)
    date_of_birth = models.DateField()
    phone = models.CharField(max_length=15)
    address = models.TextField()
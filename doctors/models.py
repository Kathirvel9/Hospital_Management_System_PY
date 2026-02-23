from django.conf import settings
from django.db import models

class Doctor(models.Model):
    user = models.OneToOneField(settings.AUTH_USER_MODEL,on_delete=models.CASCADE)
    specialization = models.CharField(max_length=100)
    experience = models.IntegerField()
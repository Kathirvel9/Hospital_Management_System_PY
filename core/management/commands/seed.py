from django.core.management.base import BaseCommand
from faker import Faker
import random

from account.models import User
from doctors.models import Doctor
from patients.models import Patient
from appointments.models import Appointments
from billing.models import Bill

fake = Faker('en_IN')


class Command(BaseCommand):

    def handle(self, *args, **kwargs):

        doctors = []
        patients = []

        # ---------------- USERS + DOCTORS ----------------
        for i in range(20):

            user = User.objects.create_user(
                username=fake.unique.user_name(),
                password="test123",
                email=fake.email(),
                role="doctor"
            )

            doctor = Doctor.objects.create(
                user=user,
                specialization=fake.job(),
                experience=random.randint(1,20)
            )

            doctors.append(doctor)

        self.stdout.write("Doctors created")


        # ---------------- USERS + PATIENTS ----------------
        for i in range(50):

            user = User.objects.create_user(
                username=fake.unique.user_name(),
                password="test123",
                email=fake.email(),
                role="patient"
            )

            patient = Patient.objects.create(
                user=user,
                phone=fake.phone_number(),
                address=fake.address(),
                date_of_birth=fake.date_of_birth()
            )

            patients.append(patient)

        self.stdout.write("Patients created")


        # ---------------- APPOINTMENTS ----------------
        appointments = []

        status = ['pending','confirmed','completed','cancelled']

        for i in range(100):

            appt = Appointments.objects.create(
                doctor=random.choice(doctors),
                patient=random.choice(patients),
                appointment_time=fake.future_datetime(),
                status=random.choice(status)
            )

            appointments.append(appt)

        self.stdout.write("Appointments created")


        # ---------------- BILLING ----------------
        for appt in appointments:

            Bill.objects.create(
                appointments=appt,
                patient=appt.patient,
                amount=round(random.uniform(300,5000),2),
                paid=random.choice([True,False])
            )

        self.stdout.write(self.style.SUCCESS("ALL FAKE DATA CREATED"))
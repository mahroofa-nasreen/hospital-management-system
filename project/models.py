from django.db import models

# Create your models here.



class Department(models.Model):
    dept_name=models.CharField(max_length=50)
    description=models.TextField()
    
    def __str__(self):
        return self.dept_name
    
class Doctor(models.Model):
    doctor_name=models.CharField(max_length=30)
    specialisation=models.CharField(max_length=30)
    dept_name=models.ForeignKey(Department,on_delete=models.CASCADE)
    doctor_image=models.ImageField(upload_to='doctors/')

    def __str__(self):
        return 'Dr. ' + self.doctor_name + ' (' + self.specialisation + ')'

class Booking(models.Model):
    patient_name=models.CharField(max_length=30)
    age=models.IntegerField()
    mobile=models.BigIntegerField()
    email=models.EmailField()
    doctor_name=models.ForeignKey(Doctor,on_delete=models.CASCADE)
    booking_date=models.DateField()
    time=models.TimeField()

    def __str__(self):
        return self.patient_name






from django.db import models

# Create your models here.
class PersonalInfo(models.Model):
    first_name = models.CharField(max_length=20)
    last_name = models.CharField(max_length=50)
    middle_name = models.CharField(max_length=30, blank=True)

    GENDER_CHOICES = [
        ('MALE', 'male'),
        ('FEMALE', 'female'),
    ]
    gender = models.CharField(choices=GENDER_CHOICES, max_length=20)
    RESISTANCE_CHOICES = [
        ('nairobi','Nairobi'),
        ('mombasa','mombasa'),
        ('nakuru','Nakuru'),

    ]
    residence =models. JSONField()
    MARITAL_STATUS_CHOICES = [
        ('married', 'Married'),
        ('single', 'Single'),
        ('divorced', 'Divorced'),
        ('complicated', 'Complicated'),
        ('open', 'Open'),
        ('caused', 'Caused'),
    ]
    marital_status = models. CharField(choices=MARITAL_STATUS_CHOICES, max_length=20)
    def __str__(self):
        return f'{self.first_name} {self.last_name}'

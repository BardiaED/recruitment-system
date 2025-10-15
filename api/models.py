from django.db import models
from django.contrib.auth.models import User

class JobPosition(models.Model):
    name = models.CharField(max_length=100, unique=True)

    def __str__(self):
        return self.name

class Applicant(models.Model):
    DEGREE_CHOICES = [
        ('PHD', 'Doctorate'),
        ('MASTER', 'Masters'),
        ('BACHELOR', 'Bachelors'),
    ]
    
    job_position = models.ForeignKey(JobPosition, on_delete=models.CASCADE, related_name='applicants')
    full_name = models.CharField(max_length=100)
    national_id = models.CharField(max_length=10, unique=True)
    phone_number = models.CharField(max_length=15)
    degree = models.CharField(max_length=10, choices=DEGREE_CHOICES)
    gpa = models.FloatField()
    created_at = models.DateTimeField(auto_now_add=True)
    tier = models.IntegerField(null=True, blank=True)

    def __str__(self):
        return self.full_name
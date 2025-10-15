from rest_framework import serializers
from .models import JobPosition, Applicant

class JobPositionSerializer(serializers.ModelSerializer):
    class Meta:
        model = JobPosition
        fields = '__all__'

class ApplicantSerializer(serializers.ModelSerializer):
    job_position = JobPositionSerializer()
    class Meta:
        model = Applicant
        fields = '__all__'

class ApplicantCreateSerializer(serializers.ModelSerializer):
    class Meta:
        model = Applicant
        exclude = ('tier',)
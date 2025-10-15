from rest_framework.generics import ListAPIView, DestroyAPIView
from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework.permissions import IsAdminUser, AllowAny
from .models import JobPosition, Applicant
from .serializers import JobPositionSerializer, ApplicantSerializer, ApplicantCreateSerializer
from django.utils import timezone
from datetime import timedelta

def recalculate_tiers_for_job(job_position):
    applicants_for_job = Applicant.objects.filter(job_position=job_position)

    if not applicants_for_job:
        return

    degree_ranking = {
        'PHD': 1,
        'MASTER': 2,
        'BACHELOR': 3,
    }

    def get_applicant_sort_key(applicant):
        degree_value = degree_ranking[applicant.degree]
        gpa_value = -applicant.gpa
        return (degree_value, gpa_value)

    sorted_applicants = sorted(list(applicants_for_job), key=get_applicant_sort_key)
    
    for index in range(len(sorted_applicants)):
        applicant = sorted_applicants[index]
        tier = (index % 3) + 1
        applicant.tier = tier
        applicant.save()

class JobPositionListView(ListAPIView):
    queryset = JobPosition.objects.all()
    serializer_class = JobPositionSerializer
    permission_classes = [AllowAny]

class RegisterView(APIView):
    permission_classes = [AllowAny]

    def post(self, request):
        serializer = ApplicantCreateSerializer(data=request.data)
        if serializer.is_valid():
            new_applicant = serializer.save()
            recalculate_tiers_for_job(new_applicant.job_position)
            return Response(serializer.data)
        return Response(serializer.errors)

class ChangeJobPositionView(APIView):
    permission_classes = [AllowAny]

    def put(self, request, pk):
        applicant = Applicant.objects.get(pk=pk)
        
        if timezone.now() > applicant.created_at + timedelta(hours=24):
            return Response({"You can no longer change your job position."})
        
        old_job = applicant.job_position
        new_job_id = request.data.get('job_position_id')
        new_job = JobPosition.objects.get(id=new_job_id)

        applicant.job_position = new_job
        applicant.save()
        
        recalculate_tiers_for_job(old_job)
        recalculate_tiers_for_job(new_job)

        return Response({"Job position updated successfully."})

class AdminApplicantListView(ListAPIView):
    queryset = Applicant.objects.all().order_by('job_position', 'tier', '-gpa')
    serializer_class = ApplicantSerializer
    permission_classes = [IsAdminUser]

class AdminChangeTierView(APIView):
    permission_classes = [IsAdminUser]

    def put(self, request, pk):
        applicant = Applicant.objects.get(pk=pk)
        new_tier = request.data.get('tier')
        applicant.tier = new_tier
        applicant.save()
        return Response({f"Tier for {applicant.full_name} updated to {new_tier}."})

class AdminDeleteApplicantView(DestroyAPIView):
    queryset = Applicant.objects.all()
    permission_classes = [IsAdminUser]
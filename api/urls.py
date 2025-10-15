from django.urls import path
from .views import *

urlpatterns = [
    path('jobs/', JobPositionListView.as_view(), name='job-list'),
    path('register/', RegisterView.as_view(), name='register-applicant'),
    path('applicants/<int:pk>/change-job/', ChangeJobPositionView.as_view(), name='change-job'),
    
    path('admin/applicants/', AdminApplicantListView.as_view(), name='admin-applicant-list'),
    path('admin/applicants/<int:pk>/change-tier/', AdminChangeTierView.as_view(), name='admin-change-tier'),
    path('admin/applicants/<int:pk>/delete/', AdminDeleteApplicantView.as_view(), name='admin-delete-applicant'),
]
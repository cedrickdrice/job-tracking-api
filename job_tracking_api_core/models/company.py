from django.db import models
from job_tracking_api_core.models import User
from job_tracking_api_core.mixins.model import BaseModel

class Company(BaseModel):
    owner = models.ForeignKey(User, related_name="company",on_delete=models.CASCADE)
    company_name = models.CharField(max_length=255)

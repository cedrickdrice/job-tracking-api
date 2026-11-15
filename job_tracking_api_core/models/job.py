from django.db import models
from job_tracking_api_core.mixins.model import BaseModel
from job_tracking_api_core.models.user import User
from job_tracking_api_core.models.company import Company
from job_tracking_api_core.models.site import Site

class Workplace(models.TextChoices):
    HYBRID = "hybrid", "Hybrid"
    REMOTE = "remote", "Remote"
    ONSITE = "onsite", "On-Site"

class Job(BaseModel):
    owner = models.ForeignKey(User, related_name="job",on_delete=models.CASCADE)
    site = models.ForeignKey(Site, on_delete=models.SET_NULL, null=True, blank=True)
    company = models.ForeignKey(Company, on_delete=models.PROTECT)
    title = models.CharField(max_length=255)
    description = models.TextField(null=True, blank=True)
    workplace = models.CharField(max_length=255, default=Workplace.REMOTE, choices=Workplace.choices)
    posting_url = models.URLField(null=True, blank=True)
    posted_on = models.DateField(null=True, blank=True)
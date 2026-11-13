from django.db import models
from job_tracking_api_core.mixins.model import BaseModel
from job_tracking_api_core.models.user import User


class Site(BaseModel):
    owner = models.ForeignKey(User, related_name="site",on_delete=models.CASCADE)
    site_name = models.CharField(max_length=255)
    icon_url = models.URLField(null=True, blank=True)

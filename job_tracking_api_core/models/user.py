from django.contrib.auth.models import AbstractUser
from job_tracking_api_core.mixins.model import BaseModel

class User(AbstractUser, BaseModel):
    pass
from django.core.validators import FileExtensionValidator
from django.db import models
from job_tracking_api_core.mixins.model import BaseModel
from job_tracking_api_core.models.site import Site
from job_tracking_api_core.models.job import Job
from job_tracking_api_core.models.user import User
from utils.files import cv_upload_path, recordings_upload_path


class ApplicationStatus(models.TextChoices):
    APPLIED = "applied"
    SCREENING = "screening", "Screening"
    INITIAL_INTERVIEW = "initial interview", "initial"
    TECHNICAL_INTERVIEW = "technical interview", "technical"
    TECHNICAL_PROJECT = "project interview", "project"
    OFFERED = "offered"
    REJECTED = "rejected"
    ARCHIVED = "archived"
    WITHDRAWN = "withdrawn"


class Application(BaseModel):
    owner = models.ForeignKey(User, related_name="application",on_delete=models.CASCADE)
    job = models.ForeignKey(Job, related_name="application",on_delete=models.PROTECT)
    site = models.ForeignKey(
        Site,
        related_name="application",
        null=True,
        blank=True,
        on_delete=models.SET_NULL,
    )
    submitted_on = models.DateField()
    status = models.CharField(max_length=100, default=ApplicationStatus.APPLIED, choices=ApplicationStatus.choices)
    notes = models.TextField(null=True, blank=True)
    cv = models.FileField(
        upload_to=cv_upload_path,
        blank=True,
        validators=[FileExtensionValidator(allowed_extensions=["pdf", "doc", "docx", "txt"])],
    )
    recording = models.FileField(
        upload_to=recordings_upload_path,
        blank=True,
        validators=[FileExtensionValidator(allowed_extensions=["mp4"])],
    )
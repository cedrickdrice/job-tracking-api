from django.db import models
from job_tracking_api_core.mixins.model import BaseModel
from job_tracking_api_core.models.application import Application
from utils.files import interview_recording_upload_path


class Interview(BaseModel):
    application = models.ForeignKey(
        Application,
        on_delete=models.CASCADE,
        related_name="interviews",
    )
    round_name = models.CharField(max_length=100)
    scheduled_at = models.DateTimeField()
    questions = models.TextField(blank=True)
    notes = models.TextField(blank=True)
    recording = models.FileField(
        upload_to=interview_recording_upload_path,
        blank=True,
    )

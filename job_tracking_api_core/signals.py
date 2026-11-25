from django.db import transaction
from django.db.models.signals import post_delete
from django.dispatch import receiver

from job_tracking_api_core.models.interview import Interview


@receiver(post_delete, sender=Interview)
def delete_interview_recording(sender, instance, **kwargs):
    recording = instance.recording
    if recording:
        storage = recording.storage
        name = recording.name
        transaction.on_commit(lambda: storage.delete(name))

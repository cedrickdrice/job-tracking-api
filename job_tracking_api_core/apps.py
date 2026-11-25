from django.apps import AppConfig


class JobTrackingAPIConfig(AppConfig):
    default_auto_field = "django.db.models.BigAutoField"
    name = "job_tracking_api_core"
    verbose_name = "Job Tracking API Core"

    def ready(self):
        import job_tracking_api_core.signals
from job_tracking_api_core.views import job
from django.urls import path, include
from rest_framework import routers

router = routers.DefaultRouter()
router.register(r"", job.JobViewSet, basename="job")
urlpatterns = [path("", include(router.urls))]
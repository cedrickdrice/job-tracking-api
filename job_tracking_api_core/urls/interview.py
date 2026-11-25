from django.urls import include, path
from rest_framework import routers

from job_tracking_api_core.views.interview import InterviewViewSet

router = routers.DefaultRouter()
router.register(r"", InterviewViewSet, basename="interview")
urlpatterns = [path("", include(router.urls))]

from rest_framework import routers
from django.urls import path, include

from job_tracking_api_core.views import company

router = routers.DefaultRouter()
router.register(r"", company.CompanyViewSet, basename="company")

urlpatterns = [path("", include(router.urls))]
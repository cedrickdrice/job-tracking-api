from rest_framework import routers
from job_tracking_api_core.views import site
from django.urls import path, include

router = routers.DefaultRouter()
router.register(r"", site.SiteViewSet, basename="site")
urlpatterns = [path("", include(router.urls))]

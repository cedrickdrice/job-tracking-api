from rest_framework import routers
from django.urls import include, path

from job_tracking_api_core.views import application

routers = routers.DefaultRouter()
routers.register(r'', application.ApplicationViewSet, basename="application")
urlpatterns = [path("", include(routers.urls))]
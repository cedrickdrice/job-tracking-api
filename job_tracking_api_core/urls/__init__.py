from django.urls import include, path
from job_tracking_api_core.urls import (
    auth
)

urlpatterns = [
 path("auth/", include(auth.urlpatterns)),
]
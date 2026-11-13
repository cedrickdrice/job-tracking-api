from django.urls import include, path
from job_tracking_api_core.urls import (
    auth,
    company,
    site,
    job
)

urlpatterns = [
 path("auth/", include(auth.urlpatterns)),
 path("jobs/", include(job.urlpatterns)),
 path("companies/", include(company.urlpatterns)),
 path("sites/", include(site.urlpatterns)),
]
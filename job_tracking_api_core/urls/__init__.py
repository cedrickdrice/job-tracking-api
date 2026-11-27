from django.urls import include, path
from job_tracking_api_core.urls import (
    application,
    auth,
    company,
    site,
    job,
    interview,
    dashboard,
)

urlpatterns = [
 path("auth/", include(auth.urlpatterns)),
 path("applications/", include(application.urlpatterns)),
 path("jobs/", include(job.urlpatterns)),
 path("companies/", include(company.urlpatterns)),
 path("sites/", include(site.urlpatterns)),
 path("interviews/", include(interview.urlpatterns)),
 path("dashboard/", include(dashboard.urlpatterns)),
]
from django.urls import path
from rest_framework_simplejwt.views import TokenObtainPairView, TokenRefreshView

from job_tracking_api_core.views.user import UserView

urlpatterns = [
    path(
        "token/", TokenObtainPairView.as_view(), name="token_obtain_pair"
    ),
    path(
        "token/refresh/", TokenRefreshView.as_view(), name="token_refresh"
    ),
    path("me/", UserView.as_view(), name="me"),
]

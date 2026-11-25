import uuid

from drf_spectacular.utils import extend_schema
from rest_framework.exceptions import ValidationError
from rest_framework.permissions import IsAuthenticated

from job_tracking_api_core.mixins.views import BaseViewSet, PublicIdLookupMixin
from job_tracking_api_core.models.interview import Interview
from job_tracking_api_core.serializers.interview import InterviewSerializer


@extend_schema(tags=["Interviews"])
class InterviewViewSet(PublicIdLookupMixin, BaseViewSet):
    queryset = Interview.objects.all()
    serializer_class = InterviewSerializer
    permission_classes = [IsAuthenticated]

    def get_queryset(self):
        queryset = (
            super()
            .get_queryset()
            .filter(application__owner=self.request.user)
            .select_related("application")
            .order_by("scheduled_at", "public_id")
        )

        application_id = self.request.query_params.get("application")
        if application_id is not None:
            try:
                application_uuid = uuid.UUID(application_id)
            except (ValueError, AttributeError, TypeError):
                raise ValidationError({
                    "application": "Malformed application UUID."
                })
            queryset = queryset.filter(application__public_id=application_uuid)

        return queryset

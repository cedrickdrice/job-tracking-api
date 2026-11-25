import uuid

from drf_spectacular.utils import extend_schema
from pathlib import Path
from django.http import FileResponse, Http404
from rest_framework.exceptions import ValidationError
from rest_framework.permissions import IsAuthenticated
from rest_framework.decorators import action

from job_tracking_api_core.mixins.views import BaseViewSet, PublicIdLookupMixin
from job_tracking_api_core.models.interview import Interview
from job_tracking_api_core.serializers.interview import InterviewSerializer
from utils.files import CONTENT_TYPES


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

    @action(detail=True, methods=["get"], url_path="recording", url_name="recording")
    def download_recording(self, request, public_id=None):
        interview = self.get_object()
        if not interview.recording:
            raise Http404("The interview has no recording.")

        extension = Path(interview.recording.name).suffix.lower()
        try:
            file_handle = interview.recording.open("rb")
        except FileNotFoundError:
            raise Http404("The interview recording is missing.")

        return FileResponse(
            file_handle,
            as_attachment=True,
            filename=f"interview-{interview.public_id}{extension}",
            content_type=CONTENT_TYPES.get(extension, "application/octet-stream"),
        )

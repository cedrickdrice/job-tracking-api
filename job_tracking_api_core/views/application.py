import uuid

from rest_framework.exceptions import ValidationError
from django.db.models.deletion import ProtectedError
from django.http.response import Http404, FileResponse
from rest_framework.response import Response
from rest_framework import status
from rest_framework.permissions import IsAuthenticated
from drf_spectacular.utils import extend_schema
from rest_framework.decorators import action
from job_tracking_api_core.mixins.views import BaseViewSet, PublicIdLookupMixin
from job_tracking_api_core.models import Application
from job_tracking_api_core.models.application import ApplicationStatus
from job_tracking_api_core.serializers.application import ApplicationSerializer
from utils.files import CONTENT_TYPES
from utils.library import _parse_date_filter
from pathlib import Path

@extend_schema(tags=["Applications"])
class ApplicationViewSet(PublicIdLookupMixin, BaseViewSet):
    queryset = Application.objects.all()
    serializer_class = ApplicationSerializer
    permission_classes = [IsAuthenticated]

    def get_queryset(self):
        queryset = super().get_queryset()
        return (
            queryset
            .filter(owner=self.request.user)
            .select_related('site', 'job', 'job__company')
            .order_by('-submitted_on')
        )

    def perform_create(self, serializer):
        serializer.save(owner=self.request.user)

    def destroy(self, request, *args, **kwargs):
        instance = self.get_object()
        try:
            self.perform_destroy(instance)
        except ProtectedError as e:
            return Response(
                {"detail": "Cannot delete a company that has associated jobs."},
                status=status.HTTP_409_CONFLICT,
            )
        return Response(status=status.HTTP_204_NO_CONTENT)

    def list(self, request, *args, **kwargs):
        queryset = self.get_queryset()

        # Status
        application_status = request.query_params.get("status")
        if application_status is not None:
            if application_status not in ApplicationStatus.values:
                raise ValidationError({"status": "Unknown application status."})
            queryset = queryset.filter(status=application_status)

        submitted_from = _parse_date_filter(
            request.query_params.get("submitted_from"),
            "submitted_from",
        )
        submitted_to = _parse_date_filter(
            request.query_params.get("submitted_to"),
            "submitted_to",
        )

        # Start date and End Date
        if submitted_from is not None and submitted_to is not None:
            if submitted_from > submitted_to:
                raise ValidationError({
                    "submitted_from": "Start date cannot be after end date."
                })

        if submitted_from is not None:
            queryset = queryset.filter(submitted_on__gte=submitted_from)
        if submitted_to is not None:
            queryset = queryset.filter(submitted_on__lte=submitted_to)

        # Company
        company = request.query_params.get("company")
        if company is not None:
            try:
                company_uuid = uuid.UUID(company)
            except (ValueError, AttributeError, TypeError):
                raise ValidationError({
                    "company": "Malformed company UUID."
                })
            queryset = queryset.filter(job__company__public_id=company_uuid)

        # Page
        page = self.paginate_queryset(queryset)
        if page is not None:
            serializer = self.get_serializer(page, many=True)
            return self.get_paginated_response(serializer.data)

        serializer = self.get_serializer(queryset, many=True)
        return Response(serializer.data)

    @action(detail=True, methods=["get"], url_path="cv", url_name="cv")
    def download_cv(self, request, public_id=None):
        application = self.get_object()
        if not application.cv:
            raise Http404("The application has no cv.")
        extension = Path(application.cv.name).suffix.lower()
        try:
            file_handle = application.cv.open("rb")
        except FileNotFoundError:
            raise Http404("The CV files is missing.")
        return FileResponse(
            file_handle,
            as_attachment=True,
            filename=f"cv-{application.public_id}{extension}",
            content_type=CONTENT_TYPES.get(extension, "application/octet-stream"),
        )

    @action(detail=True, methods=["get"], url_path="recording", url_name="recording")
    def download_recording(self, request, public_id=None):
        application = self.get_object()
        if not application.recording:
            raise Http404("The application has no recording.")
        extension = Path(application.recording.name).suffix.lower()
        try:
            file_handle = application.recording.open("rb")
        except FileNotFoundError:
            raise Http404("The Recording files is missing.")
        return FileResponse(
            file_handle,
            as_attachment=True,
            filename=f"recording-{application.public_id}{extension}",
            content_type=CONTENT_TYPES.get(extension, "application/octet-stream"),
        )
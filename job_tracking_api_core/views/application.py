from django.db.models.deletion import ProtectedError
from django.http.response import Http404, FileResponse
from rest_framework.response import Response
from rest_framework import status
from rest_framework.permissions import IsAuthenticated
from drf_spectacular.utils import extend_schema
from rest_framework.decorators import action
from job_tracking_api_core.mixins.views import BaseViewSet, PublicIdLookupMixin
from job_tracking_api_core.models import Application
from job_tracking_api_core.serializers.application import ApplicationSerializer
from utils.files import CONTENT_TYPES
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
            .select_related('site', 'job')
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

    @action(detail=True, methods=["get"], url_path="cv", url_name="cv")
    def download_cv(self, request, pk=None):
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
            filename=f"cv-{application.public_id}.{extension}",
            content_type=CONTENT_TYPES.get(extension, "application/octet-stream"),
        )
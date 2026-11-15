from django.db.models.deletion import ProtectedError
from rest_framework.response import Response
from rest_framework import status
from rest_framework.permissions import IsAuthenticated
from drf_spectacular.utils import extend_schema
from job_tracking_api_core.mixins.views import BaseViewSet, PublicIdLookupMixin
from job_tracking_api_core.models import Application
from job_tracking_api_core.serializers.application import ApplicationSerializer

@extend_schema(tags=["Applications"])
class ApplicationViewSet(PublicIdLookupMixin, BaseViewSet):
    queryset = Application.objects.all()
    serializer_class = ApplicationSerializer
    permission_classes = [IsAuthenticated]

    def get_queryset(self):
        queryset = super().get_queryset()
        return (
            queryset
            .filter(job__owner=self.request.user)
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


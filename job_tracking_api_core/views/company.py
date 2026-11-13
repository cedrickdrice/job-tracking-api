from drf_spectacular.utils import extend_schema
from rest_framework.permissions import IsAuthenticated

from job_tracking_api_core.mixins.views import BaseViewSet, PublicIdLookupMixin
from job_tracking_api_core.models import Company
from job_tracking_api_core.serializers.company import CompanySerializer

@extend_schema(tags=["Companies"])
class CompanyViewSet(PublicIdLookupMixin, BaseViewSet):
    serializer_class = CompanySerializer
    permission_classes = [IsAuthenticated]

    def get_queryset(self):
        return Company.objects.filter(owner=self.request.user).order_by("created_at")

    def perform_create(self, serializer):
        serializer.save(owner=self.request.user)
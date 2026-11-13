from job_tracking_api_core.mixins.views import BaseViewSet, PublicIdLookupMixin
from job_tracking_api_core.serializers.site import SiteSerializer
from rest_framework.permissions import IsAuthenticated
from job_tracking_api_core.models import Site
from drf_spectacular.utils import extend_schema

@extend_schema(tags=["Sites"])
class SiteViewSet(PublicIdLookupMixin, BaseViewSet):
    serializer_class = SiteSerializer
    permission_classes = [IsAuthenticated]

    def get_queryset(self):
        return Site.objects.filter(owner=self.request.user).order_by("created_at")

    def perform_create(self, serializer):
        serializer.save(owner=self.request.user)
from rest_framework import serializers

from job_tracking_api_core import models
from job_tracking_api_core.mixins.serializer import BaseSerializer
from job_tracking_api_core.models import User
from job_tracking_api_core.models.site import Site


class SiteSerializer(BaseSerializer):
    owner = serializers.SlugRelatedField(slug_field="public_id", read_only=True)
    site_name = serializers.CharField(max_length=255)
    icon_url = serializers.URLField(required=False, allow_null=True, allow_blank=True)

    class Meta(BaseSerializer.Meta):
        model = Site
        fields = BaseSerializer.Meta.fields + (
            "owner",
            "site_name",
            "icon_url"
        )
from job_tracking_api_core.mixins.serializer import BaseSerializer
from rest_framework import serializers
from job_tracking_api_core.models.company import Company
class CompanySerializer(BaseSerializer):
    owner = serializers.SlugRelatedField(slug_field="public_id", read_only=True)
    company_name = serializers.CharField(max_length=255)

    class Meta(BaseSerializer.Meta):
        model = Company
        fields = BaseSerializer.Meta.fields + ("company_name", "owner")
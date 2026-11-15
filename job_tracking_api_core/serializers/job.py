from rest_framework import serializers
from job_tracking_api_core.mixins.serializer import BaseSerializer
from job_tracking_api_core.models.company import Company
from job_tracking_api_core.models.site import Site
from job_tracking_api_core.models.job import Job, Workplace


class JobSerializer(BaseSerializer):
    owner = serializers.SlugRelatedField(slug_field="public_id", read_only=True)
    company = serializers.SlugRelatedField(
        slug_field="public_id",
        queryset=Company.objects.all(),
    )
    site = serializers.SlugRelatedField(
        slug_field="public_id",
        queryset=Site.objects.all(),
        required=False,
        allow_null=True,
    )
    title = serializers.CharField(max_length=255)
    description = serializers.CharField(
        required=False,
        allow_null=True,
        allow_blank=True,
    )
    workplace = serializers.ChoiceField(choices=Workplace.choices, default=Workplace.REMOTE)
    posting_url = serializers.URLField(
        required=False,
        allow_null=True,
        allow_blank=True,
    )
    posted_on = serializers.DateField(required=False, allow_null=True)

    class Meta(BaseSerializer.Meta):
        model = Job
        fields = BaseSerializer.Meta.fields + (
            "owner",
            "company",
            "site",
            "title",
            "description",
            "workplace",
            "posting_url",
            "posted_on",
        )

    def validate_company(self, company):
        request = self.context.get("request")
        if company.owner_id != request.user.id:
            raise serializers.ValidationError(
                "Company with this public_id does not exist."
            )
        return company

    def validate_site(self, site):
        request = self.context.get("request")
        if site is not None and site.owner_id != request.user.id:
            raise serializers.ValidationError(
                "Site with this public_id does not exist."
            )
        return site
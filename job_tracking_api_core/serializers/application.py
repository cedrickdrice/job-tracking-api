from rest_framework import serializers
from job_tracking_api_core.mixins.serializer import BaseSerializer
from job_tracking_api_core.models import Job, Site
from job_tracking_api_core.models.application import ApplicationStatus, Application
from django.utils import timezone


class ApplicationSerializer(BaseSerializer):
    owner = serializers.SlugRelatedField(slug_field="public_id", read_only=True)
    job = serializers.SlugRelatedField(slug_field="public_id", queryset=Job.objects.all())
    site = serializers.SlugRelatedField(
        slug_field="public_id",
        queryset=Site.objects.all(),
        required=False,
        allow_null=True,
    )
    submitted_on = serializers.DateField()
    status = serializers.ChoiceField(choices=ApplicationStatus.choices, default=ApplicationStatus.APPLIED)
    notes = serializers.CharField(required=False)

    class Meta(BaseSerializer.Meta):
        model = Application
        fields = BaseSerializer.Meta.fields + (
            "owner",
            "job",
            "site",
            "submitted_on",
            "status",
            "notes",
        )

    def validate_job(self, job):
        request = self.context.get("request")
        if job.owner_id != request.user.id:
            raise serializers.ValidationError(
                "Job with this public_id does not exist."
            )
        return job

    def validate_site(self, site):
        request = self.context.get("request")
        if site is not None and site.owner_id != request.user.id:
            raise serializers.ValidationError(
                "Site with this public_id does not exist."
            )
        return site

    def validate_submitted_on(self, submitted_on):
        if submitted_on > timezone.localdate():
            raise serializers.ValidationError("Submitted date cannot be in the future.")
        return submitted_on
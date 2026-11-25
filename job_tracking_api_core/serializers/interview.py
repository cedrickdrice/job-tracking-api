from job_tracking_api_core.mixins.serializer import BaseSerializer
from rest_framework import serializers
from job_tracking_api_core.models import Application
from job_tracking_api_core.models.interview import Interview


class InterviewSerializer(BaseSerializer):
    application = serializers.SlugRelatedField(slug_field="public_id", queryset=Application.objects.all())
    round_name = serializers.CharField(
        max_length=100,
        allow_blank=False,
        trim_whitespace=True,
    )
    scheduled_at = serializers.DateTimeField()
    questions = serializers.CharField(
        allow_blank=True,
        required=False,
        default="",
    )
    notes = serializers.CharField(
        allow_blank=True,
        required=False,
        default="",
    )

    class Meta(BaseSerializer.Meta):
        model = Interview
        fields = BaseSerializer.Meta.fields + (
            "application",
            "round_name",
            "scheduled_at",
            "questions",
            "notes",
        )

    def validate_application(self, application):
        request = self.context.get("request")
        if application.owner_id != request.user.id:
            raise serializers.ValidationError(
                "Application with this public_id does not exist."
            )
        return application
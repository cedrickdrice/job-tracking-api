from job_tracking_api_core.mixins.serializer import BaseSerializer
from rest_framework import serializers
from job_tracking_api_core.models import Application
from job_tracking_api_core.models.interview import Interview
from utils.files import (
    ALLOWED_RECORDING_EXTENSIONS,
    MAX_RECORDING_SIZE,
    _is_mkv,
    _is_mp4,
)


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
    recording = serializers.FileField(
        required=False,
        write_only=True,
        allow_empty_file=True,
    )
    has_recording = serializers.SerializerMethodField()

    class Meta(BaseSerializer.Meta):
        model = Interview
        fields = BaseSerializer.Meta.fields + (
            "application",
            "round_name",
            "scheduled_at",
            "questions",
            "notes",
            "recording",
            "has_recording",
        )

    # Validate Functions
    def validate_application(self, application):
        request = self.context.get("request")
        if application.owner_id != request.user.id:
            raise serializers.ValidationError(
                "Application with this public_id does not exist."
            )
        return application

    def validate_recording(self, recording):
        if recording.size == 0:
            raise serializers.ValidationError("File is empty.")
        if recording.size > MAX_RECORDING_SIZE:
            raise serializers.ValidationError("File is larger than 500 MB.")
        extension = recording.name.lower().rsplit(".", 1)[-1]
        if f".{extension}" not in ALLOWED_RECORDING_EXTENSIONS:
            raise serializers.ValidationError("Only MP4 or Matroska MKV files are accepted.")
        is_valid = _is_mkv(recording) if extension == "mkv" else _is_mp4(recording)
        if not is_valid:
            raise serializers.ValidationError(
                f"The file content does not match a valid {extension.upper()} file."
            )
        return recording

    # Computed Fields
    def get_has_recording(self, interview):
        return bool(interview.recording and interview.recording.name)

    # Actions
    def update(self, instance, validated_data):
        previous_recording = instance.recording
        previous_name = previous_recording.name
        previous_storage = previous_recording.storage

        updated = super().update(instance, validated_data)

        if (
            "recording" in validated_data
            and previous_name
            and previous_name != updated.recording.name
        ):
            previous_storage.delete(previous_name)

        return updated
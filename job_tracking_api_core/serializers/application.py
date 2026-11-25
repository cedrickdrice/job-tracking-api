from rest_framework import serializers
from job_tracking_api_core.mixins.serializer import BaseSerializer
from job_tracking_api_core.models import Job, Site
from job_tracking_api_core.models.application import ApplicationStatus, Application
from django.utils import timezone
from pathlib import Path
from utils.files import MAX_CV_SIZE, ALLOWED_CV_EXTENSIONS, OLE_HEADER, _is_docx, _is_text, MAX_RECORDING_SIZE, \
    ALLOWED_RECORDING_EXTENSIONS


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
    cv = serializers.FileField(required=False, write_only=True, allow_empty_file=True)
    recording = serializers.FileField(required=False, write_only=True, allow_empty_file=True)

    class Meta(BaseSerializer.Meta):
        model = Application
        fields = BaseSerializer.Meta.fields + (
            "owner",
            "job",
            "site",
            "submitted_on",
            "status",
            "notes",
            "cv",
            "recording",
            "has_recording"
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

    def validate_cv(self, upload):
        if upload.size == 0:
            raise serializers.ValidationError("File is empty.")
        if upload.size > MAX_CV_SIZE:
            raise serializers.ValidationError("File is larger than 10 MB.")
        name = upload.name.lower()

        if not name.endswith(ALLOWED_CV_EXTENSIONS):
            raise serializers.ValidationError("Only PDF, DOC, DOCX, or TXT files are accepted.")

        ext = Path(name).suffix
        head = upload.read(8)
        upload.seek(0)

        if ext == ".pdf":
            valid = head.startswith(b"%PDF-")
        elif ext == ".doc":
            valid = head == OLE_HEADER
        elif ext == ".docx":
            valid = head.startswith(b"PK\x03\x04") and _is_docx(upload)
        else:  # .txt
            valid = _is_text(upload)

        if not valid:
            raise serializers.ValidationError(f"The file content does not match a valid {ext} file.")
        return upload

    def validate_recording(self, recording):
        if recording.size == 0:
            raise serializers.ValidationError("File is empty.")
        if recording.size > MAX_RECORDING_SIZE:
            raise serializers.ValidationError("File is larger than 500 MB.")
        name = recording.name.lower()

        if not name.endswith(ALLOWED_RECORDING_EXTENSIONS):
            raise serializers.ValidationError("Only MP4 files are accepted.")

        return recording

    def get_has_recording(self):
        return bool(self.recording)
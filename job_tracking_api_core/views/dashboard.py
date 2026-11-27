from django.db.models import Count, DateField
from django.db.models.functions import TruncWeek
from rest_framework.permissions import IsAuthenticated
from rest_framework.response import Response
from rest_framework.views import APIView

from job_tracking_api_core.models.application import Application, ApplicationStatus
from job_tracking_api_core.serializers.dashboard import DashboardSerializer


class DashboardView(APIView):
    permission_classes = [IsAuthenticated]

    def get(self, request):
        applications = Application.objects.filter(owner=request.user)

        counts_by_status = {status: 0 for status in ApplicationStatus.values}
        status_counts = (
            applications.values("status")
            .annotate(count=Count("pk"))
        )
        for item in status_counts:
            counts_by_status[item["status"]] = item["count"]

        weekly_counts = (
            applications.annotate(
                week_start=TruncWeek("submitted_on", output_field=DateField())
            )
            .values("week_start")
            .annotate(count=Count("pk"))
            .order_by("week_start")
        )

        payload = {
            "total_applications": applications.count(),
            "counts_by_status": counts_by_status,
            "applications_per_week": list(weekly_counts),
        }
        return Response(DashboardSerializer(payload).data)

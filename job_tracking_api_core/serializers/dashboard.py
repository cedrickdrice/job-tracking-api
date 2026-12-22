from rest_framework import serializers


class ApplicationWeekSerializer(serializers.Serializer):
    week_start = serializers.DateField()
    count = serializers.IntegerField(min_value=0)


class DashboardSerializer(serializers.Serializer):
    total_applications = serializers.IntegerField(min_value=0)
    counts_by_status = serializers.DictField(
        child=serializers.IntegerField(min_value=0)
    )
    applications_per_week = ApplicationWeekSerializer(many=True)

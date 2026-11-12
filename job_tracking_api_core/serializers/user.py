from job_tracking_api_core.mixins.serializer import BaseSerializer
from job_tracking_api_core.models import User
from rest_framework import serializers

class UserSerializer(BaseSerializer):
    username = serializers.CharField(read_only=True)
    email = serializers.EmailField(read_only=True)
    first_name = serializers.CharField(read_only=True)
    last_name = serializers.CharField(read_only=True)


    class Meta(BaseSerializer.Meta):
        fields = BaseSerializer.Meta.fields + (
            'username',
            'email',
            'first_name',
            'last_name'
        )
        model = User
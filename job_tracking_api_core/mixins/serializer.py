from rest_framework import serializers

class BaseSerializer(serializers.ModelSerializer):
    public_id = serializers.UUIDField(read_only=True)
    created_at = serializers.DateTimeField(read_only=True)
    updated_at = serializers.DateTimeField(read_only=True)

    class Meta:
        fields = ('public_id', 'created_at', 'updated_at')
        read_only_fields = ["public_id"]

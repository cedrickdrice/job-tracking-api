from rest_framework.generics import RetrieveAPIView
from rest_framework.permissions import IsAuthenticated
from job_tracking_api_core.serializers.user import UserSerializer


class UserView(RetrieveAPIView):
    serializer_class = UserSerializer
    permission_classes = [IsAuthenticated]

    def get_object(self):
        return self.request.user
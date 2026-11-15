from rest_framework import viewsets

class BaseViewSet(viewsets.ModelViewSet):
    http_method_names = ["get", "post", "patch", "delete", "head"]

class PublicIdLookupMixin:
    lookup_field = "public_id"
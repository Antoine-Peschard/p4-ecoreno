from rest_framework import viewsets

from .models import Demande
from .serializers import DemandeSerializer

from rest_framework.permissions import IsAdminUser


class DemandeViewSet(viewsets.ModelViewSet):
    """API endpoint to list, create, update and delete renovation requests."""

    queryset = Demande.objects.all().order_by("id")
    serializer_class = DemandeSerializer
    http_method_names = ["get", "post", "put", "delete"]

    def get_permissions(self):
        """Only staff members can delete a request."""
        if self.action == "destroy":
            return [IsAdminUser()]
        return super().get_permissions()
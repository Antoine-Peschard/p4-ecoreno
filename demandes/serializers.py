from rest_framework import serializers

from .models import Demande


class DemandeSerializer(serializers.ModelSerializer):
    """Converts requests to and from JSON and validates incoming data."""
    class Meta:
        model = Demande
        fields = ["id", "name", "owner", "budget", "description", "impact", "status"]

    def validate_name(self, value):
        """Reject a blan request name."""
        if not value.strip():
            raise serializers.ValidationError("Le nom de la demande est obligatoire")
        return value

    def validate_owner(self, value):
        """Reject a blank request name."""
        if not value.strip():
            raise serializers.ValidationError("Le nom du client est obligatoire")
        return value

    def validate_budget(self, value):
        """Reject a budget of zero or less."""
        if value <= 0:
            raise serializers.ValidationError("Le budget doit être positif")
        return value
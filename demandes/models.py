from django.db import models


class DemandeStatus(models.TextChoices):
    """Possible states of a renovation request."""
    PLANNED = "PLANNED", "Planifié"
    IN_PROGRESS = "IN_PROGRESS", "En cours"
    COMPLETED = "COMPLETED", "Terminé"


class Demande(models.Model):
    """A renovation request made by a client."""
    name = models.CharField(max_length=255)
    owner = models.CharField(max_length=255)
    budget = models.DecimalField(max_digits=10, decimal_places=2)
    description = models.TextField(blank=True, default="")
    impact = models.CharField(max_length=255, default="Impact estimé à calculer")
    status = models.CharField(
        max_length=20,
        choices=DemandeStatus.choices,
        default=DemandeStatus.PLANNED,
    )

    def __str__(self):
        return self.name
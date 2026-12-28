from django.db import models
from utilisateurs.models import Utilisateur


class OffreEmploi(models.Model):

    TYPES_CONTRAT = [
        ('CDI', 'Contrat à durée indéterminée'),
        ('CDD', 'Contrat à durée déterminée'),
        ('STAGE', 'Stage'),
        ('ALTERNANCE', 'Alternance'),
    ]

    entreprise = models.ForeignKey(
        Utilisateur,
        on_delete=models.CASCADE,
        related_name='offres'
    )

    titre = models.CharField(max_length=200)
    description = models.TextField()
    type_contrat = models.CharField(
        max_length=20,
        choices=TYPES_CONTRAT
    )
    localisation = models.CharField(max_length=150)
    date_publication = models.DateTimeField(auto_now_add=True)
    date_limite = models.DateField()
    active = models.BooleanField(default=True)

    def __str__(self):
        return self.titre
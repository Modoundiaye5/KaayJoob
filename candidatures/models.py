from django.db import models
from django.conf import settings
from django.utils import timezone


class Candidature(models.Model):
    STATUTS = [
        ('EN_ATTENTE', 'En attente'),
        ('ACCEPTEE', 'Acceptée'),
        ('REFUSEE', 'Refusée'),
    ]

    etudiant = models.ForeignKey(
        settings.AUTH_USER_MODEL,
        on_delete=models.CASCADE,
        related_name='candidatures'
    )

    offre = models.ForeignKey(
        'offres.OffreEmploi',
        on_delete=models.CASCADE,
        related_name='candidatures'
    )

    date_candidature = models.DateTimeField(auto_now_add=True)

    statut = models.CharField(
        max_length=20,
        choices=STATUTS,
        default='EN_ATTENTE'
    )

    lettre_motivation = models.TextField(blank=True)

    class Meta:
        unique_together = ('etudiant', 'offre')

    def __str__(self):
        return f"{self.etudiant.username} - {self.offre}"


class Document(models.Model):
    candidature = models.ForeignKey(
        Candidature,
        on_delete=models.CASCADE,
        related_name='documents'
    )

    type_document = models.CharField(max_length=100)
    fichier = models.FileField(
        upload_to='candidatures/documents/'
    )
    date_ajout = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.type_document


class Notification(models.Model):
    utilisateur = models.ForeignKey(
        settings.AUTH_USER_MODEL,
        on_delete=models.CASCADE,
        related_name='notifications'
    )

    titre = models.CharField(max_length=200)
    message = models.TextField()
    date_creation = models.DateTimeField(auto_now_add=True)
    lu = models.BooleanField(default=False)

    class Meta:
        ordering = ['-date_creation']

    def __str__(self):
        return self.titre


class HistoriqueCandidature(models.Model):
    candidature = models.ForeignKey(
        Candidature,
        on_delete=models.CASCADE,
        related_name='historique'
    )

    ancien_statut = models.CharField(max_length=50)
    nouveau_statut = models.CharField(max_length=50)
    date_modification = models.DateTimeField(auto_now_add=True)
    commentaire = models.TextField(blank=True)

    class Meta:
        ordering = ['-date_modification']

    def __str__(self):
        return f"Historique candidature {self.candidature.id}"


class MessageContact(models.Model):
    entreprise = models.ForeignKey(
        settings.AUTH_USER_MODEL,
        on_delete=models.CASCADE,
        related_name='messages_envoyes'
    )

    etudiant = models.ForeignKey(
        settings.AUTH_USER_MODEL,
        on_delete=models.CASCADE,
        related_name='messages_recus'
    )

    objet = models.CharField(max_length=200, default='')
    contenu = models.TextField(default='')
    date_envoi = models.DateTimeField(default=timezone.now)
    lu = models.BooleanField(default=False)

    class Meta:
        ordering = ['-date_envoi']

    def __str__(self):
        return (
            f"{self.entreprise.username} → "
            f"{self.etudiant.username} : {self.objet}"
        )


class ReponseMessage(models.Model):
    message = models.ForeignKey(
        MessageContact,
        on_delete=models.CASCADE,
        related_name='reponses'
    )

    expediteur = models.ForeignKey(
        settings.AUTH_USER_MODEL,
        on_delete=models.CASCADE,
        related_name='reponses_envoyees'
    )

    contenu = models.TextField()
    date_envoi = models.DateTimeField(auto_now_add=True)
    lu = models.BooleanField(default=False)

    class Meta:
        ordering = ['date_envoi']

    def __str__(self):
        return (
            f"Réponse de {self.expediteur.username} "
            f"au message {self.message.id}"
        )
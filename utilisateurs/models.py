from django.contrib.auth.models import AbstractUser
from django.db import models


class Utilisateur(AbstractUser):

    ROLES = [
        ('ETUDIANT', 'Étudiant'),
        ('ENTREPRISE', 'Entreprise'),
        ('ADMINISTRATEUR', 'Administrateur'),
    ]

    role = models.CharField(
        max_length=20,
        choices=ROLES,
        default='ETUDIANT'
    )

    telephone = models.CharField(
        max_length=20,
        blank=True,
        null=True
    )

    email = models.EmailField(unique=True)

    def __str__(self):
        return f"{self.username} - {self.role}"


class ProfilEtudiant(models.Model):

    utilisateur = models.OneToOneField(
        Utilisateur,
        on_delete=models.CASCADE,
        related_name='profil_etudiant'
    )

    photo = models.ImageField(
        upload_to='profils/photos/',
        blank=True,
        null=True
    )

    prenom = models.CharField(max_length=100)
    nom = models.CharField(max_length=100)
    formation = models.CharField(max_length=150)
    niveau_etude = models.CharField(max_length=100)

    adresse = models.CharField(max_length=200, blank=True)
    biographie = models.TextField(blank=True)

    cv = models.FileField(
        upload_to='profils/cv/',
        blank=True,
        null=True
    )

    lettre_motivation = models.FileField(
        upload_to='profils/lettres_motivation/',
        blank=True,
        null=True
    )

    competences = models.TextField(blank=True)
    experiences = models.TextField(blank=True)
    langues = models.TextField(blank=True)

    linkedin = models.URLField(blank=True)
    portfolio = models.URLField(blank=True)

    def __str__(self):
        return f"{self.prenom} {self.nom}"


class ProfilEntreprise(models.Model):

    utilisateur = models.OneToOneField(
        Utilisateur,
        on_delete=models.CASCADE,
        related_name='profil_entreprise'
    )

    nom_entreprise = models.CharField(max_length=150)
    secteur_activite = models.CharField(max_length=150)
    description = models.TextField(blank=True)
    adresse = models.CharField(max_length=200)
    site_web = models.URLField(blank=True)

    def __str__(self):
        return self.nom_entreprise
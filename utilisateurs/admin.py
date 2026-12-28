from django.contrib import admin
from django.contrib.auth.admin import UserAdmin

from .models import (
    Utilisateur,
    ProfilEtudiant,
    ProfilEntreprise
)


@admin.register(Utilisateur)
class UtilisateurAdmin(UserAdmin):
    list_display = ('username', 'email', 'role', 'is_active')
    list_filter = ('role', 'is_active')
    search_fields = ('username', 'email')


admin.site.register(ProfilEtudiant)
admin.site.register(ProfilEntreprise)
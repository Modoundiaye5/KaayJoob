from django.contrib import admin
from .models import OffreEmploi


@admin.register(OffreEmploi)
class OffreEmploiAdmin(admin.ModelAdmin):
    list_display = (
        'titre',
        'entreprise',
        'type_contrat',
        'localisation',
        'date_publication',
        'active'
    )

    list_filter = ('type_contrat', 'active')
    search_fields = ('titre', 'localisation')
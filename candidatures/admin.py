from django.contrib import admin

from .models import (
    Candidature,
    Document,
    Notification,
    HistoriqueCandidature
)


@admin.register(Candidature)
class CandidatureAdmin(admin.ModelAdmin):
    list_display = (
        'etudiant',
        'offre',
        'date_candidature',
        'statut'
    )
    list_filter = ('statut', 'date_candidature')
    search_fields = ('etudiant__username', 'offre__titre')


admin.site.register(Document)
admin.site.register(Notification)
admin.site.register(HistoriqueCandidature)
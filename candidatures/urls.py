from django.urls import path
from . import views

urlpatterns = [

    path(
        'postuler/<int:offre_id>/',
        views.postuler,
        name='postuler'
    ),

    path(
    'mes-messages-entreprise/',
    views.mes_messages_entreprise,
    name='mes_messages_entreprise'
),

    path(
    'conversation/<int:message_id>/',
    views.conversation_message,
    name='conversation_message'
),

    path(
    'mes-messages/',
    views.mes_messages,
    name='mes_messages'
),

    path(
        'candidatures-recues/',
        views.candidatures_recues,
        name='candidatures_recues'
    ),

    path(
        'changer-statut/<int:candidature_id>/',
        views.changer_statut,
        name='changer_statut'
    ),

    path(
        'mes-candidatures/',
        views.mes_candidatures,
        name='mes_candidatures'
    ),

    path(
        'mes-notifications/',
        views.mes_notifications,
        name='mes_notifications'
    ),

    path(
        'notifications/<int:notification_id>/lue/',
        views.marquer_notification_lue,
        name='marquer_notification_lue'
    ),

    path(
        'contacter-etudiant/<int:profil_id>/',
        views.contacter_etudiant,
        name='contacter_etudiant'
    ),

]
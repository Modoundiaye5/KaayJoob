from django.db.models import Q

from .models import (
    MessageContact,
    ReponseMessage,
    Notification
)


def compteurs_utilisateur(request):

    if not request.user.is_authenticated:
        return {
            'messages_non_lus': 0,
            'notifications_non_lues': 0,
        }

    utilisateur = request.user

    # Réponses reçues et non lues
    reponses_non_lues = ReponseMessage.objects.filter(
        Q(message__etudiant=utilisateur) |
        Q(message__entreprise=utilisateur),
        lu=False
    ).exclude(
        expediteur=utilisateur
    ).count()

    # Messages initiaux non lus par l'étudiant
    messages_initiaux_non_lus = 0

    if utilisateur.role == 'ETUDIANT':
        messages_initiaux_non_lus = MessageContact.objects.filter(
            etudiant=utilisateur,
            lu=False
        ).count()

    # Total des messages non lus
    total_messages_non_lus = (
        reponses_non_lues + messages_initiaux_non_lus
    )

    # Notifications non lues
    total_notifications_non_lues = Notification.objects.filter(
        utilisateur=utilisateur,
        lu=False
    ).count()

    return {
        'messages_non_lus': total_messages_non_lus,
        'notifications_non_lues': total_notifications_non_lues,
    }
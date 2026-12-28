from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.decorators import login_required
from django.contrib import messages
from django.views.decorators.http import require_POST

from offres.models import OffreEmploi

from utilisateurs.models import ProfilEtudiant, ProfilEntreprise

from .models import (
    Candidature,
    HistoriqueCandidature,
    Notification,
    MessageContact,
    ReponseMessage
)

from .models import (
    Candidature,
    HistoriqueCandidature,
    Notification,
    MessageContact
)

from .forms import CandidatureForm


@login_required
def postuler(request, offre_id):

    offre = get_object_or_404(
        OffreEmploi,
        id=offre_id
    )

    if request.user.role != 'ETUDIANT':
        messages.error(
            request,
            "Seuls les étudiants peuvent postuler."
        )
        return redirect('liste_offres')

    candidature_existante = Candidature.objects.filter(
        offre=offre,
        etudiant=request.user
    ).exists()

    if candidature_existante:
        messages.warning(
            request,
            "Vous avez déjà postulé à cette offre."
        )
        return redirect('liste_offres')

    if request.method == 'POST':

        form = CandidatureForm(
            request.POST,
            request.FILES
        )

        if form.is_valid():

            candidature = form.save(commit=False)

            candidature.offre = offre
            candidature.etudiant = request.user

            candidature.save()

            Notification.objects.create(
                utilisateur=offre.entreprise,
                titre="Nouvelle candidature",
                message=(
                    f"{request.user.username} a postulé "
                    f"à votre offre : {offre.titre}"
                )
            )

            messages.success(
                request,
                "Votre candidature a été envoyée avec succès."
            )

            return redirect('mes_candidatures')

    else:
        form = CandidatureForm()

    return render(
        request,
        'candidatures/postuler.html',
        {
            'form': form,
            'offre': offre
        }
    )


@login_required
def candidatures_recues(request):

    if request.user.role != 'ENTREPRISE':
        messages.error(
            request,
            "Accès réservé aux entreprises."
        )
        return redirect('accueil')

    candidatures = Candidature.objects.filter(
        offre__entreprise=request.user
    ).select_related(
        'etudiant',
        'offre'
    ).order_by('-date_candidature')

    return render(
        request,
        'candidatures/candidatures_recues.html',
        {
            'candidatures': candidatures
        }
    )


@login_required
@require_POST
def changer_statut(request, candidature_id):

    if request.user.role != 'ENTREPRISE':
        messages.error(
            request,
            "Vous n'avez pas l'autorisation."
        )
        return redirect('accueil')

    candidature = get_object_or_404(
        Candidature,
        id=candidature_id,
        offre__entreprise=request.user
    )

    nouveau_statut = request.POST.get('statut')

    statuts_valides = [
        choix[0] for choix in Candidature.STATUTS
    ]

    if nouveau_statut not in statuts_valides:
        messages.error(
            request,
            "Statut invalide."
        )
        return redirect('candidatures_recues')

    ancien_statut = candidature.statut

    candidature.statut = nouveau_statut
    candidature.save()

    HistoriqueCandidature.objects.create(
        candidature=candidature,
        ancien_statut=ancien_statut,
        nouveau_statut=nouveau_statut
    )

    Notification.objects.create(
        utilisateur=candidature.etudiant,
        titre="Mise à jour de candidature",
        message=(
            f"Votre candidature pour l'offre "
            f"'{candidature.offre.titre}' "
            f"a changé de statut : {nouveau_statut}."
        )
    )

    messages.success(
        request,
        "Le statut de la candidature a été modifié."
    )

    return redirect('candidatures_recues')


@login_required
def mes_candidatures(request):

    candidatures = Candidature.objects.filter(
        etudiant=request.user
    ).select_related(
        'offre'
    ).order_by('-date_candidature')

    return render(
        request,
        'candidatures/mes_candidatures.html',
        {
            'candidatures': candidatures
        }
    )


@login_required
def mes_notifications(request):

    notifications = Notification.objects.filter(
        utilisateur=request.user
    ).order_by('-date_creation')

    return render(
        request,
        'candidatures/mes_notifications.html',
        {
            'notifications': notifications
        }
    )


@login_required
@require_POST
def marquer_notification_lue(request, notification_id):

    notification = get_object_or_404(
        Notification,
        id=notification_id,
        utilisateur=request.user
    )

    notification.lu = True

    notification.save(
        update_fields=['lu']
    )

    messages.success(
        request,
        "Notification marquée comme lue."
    )

    return redirect('mes_notifications')


@login_required
def contacter_etudiant(request, profil_id):

    # Vérifier que l'utilisateur est une entreprise
    if request.user.role != 'ENTREPRISE':
        messages.error(
            request,
            "Accès réservé aux entreprises."
        )
        return redirect('accueil')

    # Récupérer le profil étudiant
    profil = get_object_or_404(
        ProfilEtudiant,
        id=profil_id
    )

    etudiant = profil.utilisateur

    if etudiant.role != 'ETUDIANT':
        messages.error(
            request,
            "Ce profil n'est pas celui d'un étudiant."
        )
        return redirect('liste_profils_etudiants')

    # Traitement du formulaire
    if request.method == 'POST':

        objet = request.POST.get(
            'objet',
            ''
        ).strip()

        contenu = request.POST.get(
            'contenu',
            ''
        ).strip()

        if not objet or not contenu:

            messages.error(
                request,
                "Veuillez remplir tous les champs."
            )

        else:

            # Enregistrer le message
            MessageContact.objects.create(
                entreprise=request.user,
                etudiant=etudiant,
                objet=objet,
                contenu=contenu
            )

            # Récupérer le nom de l'entreprise
            profil_entreprise = ProfilEntreprise.objects.filter(
                utilisateur=request.user
            ).first()

            nom_entreprise = (
                profil_entreprise.nom_entreprise
                if profil_entreprise
                else request.user.username
            )

            # Envoyer une notification
            Notification.objects.create(
                utilisateur=etudiant,
                titre="Nouveau message d'une entreprise",
                message=(
                    f"L'entreprise {nom_entreprise} "
                    f"vous a envoyé un message : {objet}"
                )
            )

            messages.success(
                request,
                "Votre message a été envoyé avec succès."
            )

            return redirect(
                'detail_profil_etudiant',
                profil_id=profil.id
            )

    return render(
        request,
        'candidatures/contacter_etudiant.html',
        {
            'profil': profil
        }
    )

@login_required
def mes_messages(request):

    if request.user.role != 'ETUDIANT':
        messages.error(
            request,
            "Cette page est réservée aux étudiants."
        )
        return redirect('accueil')

    messages_recus = MessageContact.objects.filter(
        etudiant=request.user
    ).select_related(
        'entreprise'
    ).order_by('-date_envoi')

    # Marquer les messages comme lus
    messages_recus.filter(lu=False).update(lu=True)

    return render(
        request,
        'candidatures/mes_messages.html',
        {
            'messages_recus': messages_recus
        }
    )

@login_required
def conversation_message(request, message_id):
    message = get_object_or_404(
        MessageContact.objects.select_related(
            'entreprise',
            'etudiant'
        ),
        id=message_id
    )

    # Vérifier que l'utilisateur participe à la conversation
    if request.user != message.etudiant and request.user != message.entreprise:
        messages.error(
            request,
            "Vous n'avez pas accès à cette conversation."
        )
        return redirect('accueil')

    # Déterminer le destinataire
    if request.user == message.etudiant:
        destinataire = message.entreprise
    else:
        destinataire = message.etudiant

    # Marquer comme lues les réponses reçues
    message.reponses.exclude(
        expediteur=request.user
    ).filter(
        lu=False
    ).update(lu=True)

    # Envoyer une réponse
    if request.method == 'POST':
        contenu = request.POST.get('contenu', '').strip()

        if contenu:
            ReponseMessage.objects.create(
                message=message,
                expediteur=request.user,
                contenu=contenu
            )

            Notification.objects.create(
                utilisateur=destinataire,
                titre="Nouvelle réponse à un message",
                message=(
                    f"{request.user.username} "
                    f"a répondu à votre message : {message.objet}"
                )
            )

            messages.success(
                request,
                "Votre réponse a été envoyée."
            )

            return redirect(
                'conversation_message',
                message_id=message.id
            )

        messages.error(
            request,
            "Veuillez écrire un message avant de l'envoyer."
        )

    reponses = message.reponses.select_related(
        'expediteur'
    ).all()

    return render(
        request,
        'candidatures/conversation_message.html',
        {
            'message': message,
            'reponses': reponses
        }
    )
@login_required
def mes_messages_entreprise(request):

    if request.user.role != 'ENTREPRISE':
        messages.error(
            request,
            "Cette page est réservée aux entreprises."
        )
        return redirect('accueil')

    messages_envoyes = MessageContact.objects.filter(
        entreprise=request.user
    ).select_related(
        'etudiant'
    ).prefetch_related(
        'reponses__expediteur'
    ).order_by('-date_envoi')

    return render(
        request,
        'candidatures/mes_messages_entreprise.html',
        {
            'messages_envoyes': messages_envoyes
        }
    )
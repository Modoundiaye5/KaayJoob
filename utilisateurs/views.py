from pathlib import Path

from django.http import FileResponse, Http404
from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth import login, authenticate, logout
from django.contrib.auth.decorators import login_required
from django.contrib import messages
from django.db.models import Q

from candidatures.models import Candidature, Notification
from offres.models import OffreEmploi

from .models import ProfilEtudiant
from .forms import InscriptionForm


# ==========================================
# INSCRIPTION
# ==========================================

def inscription(request):

    if request.method == 'POST':
        form = InscriptionForm(request.POST)

        if form.is_valid():
            utilisateur = form.save()
            login(request, utilisateur)
            return redirect('accueil')

        else:
            print("ERREURS DU FORMULAIRE :", form.errors)

    else:
        form = InscriptionForm()

    return render(
        request,
        'utilisateurs/inscription.html',
        {'form': form}
    )


# ==========================================
# TABLEAU DE BORD ENTREPRISE
# ==========================================

@login_required
def tableau_de_bord_entreprise(request):

    if request.user.role != 'ENTREPRISE':
        messages.error(request, "Accès réservé aux entreprises.")
        return redirect('accueil')

    nombre_offres = OffreEmploi.objects.filter(
        entreprise=request.user
    ).count()

    candidatures = Candidature.objects.filter(
        offre__entreprise=request.user
    )

    return render(
        request,
        'utilisateurs/tableau_de_bord_entreprise.html',
        {
            'nombre_offres': nombre_offres,
            'nombre_candidatures': candidatures.count(),
            'candidatures_acceptees': candidatures.filter(
                statut='ACCEPTEE'
            ).count(),
            'candidatures_en_attente': candidatures.filter(
                statut='EN_ATTENTE'
            ).count(),
            'candidatures_refusees': candidatures.filter(
                statut='REFUSEE'
            ).count(),
        }
    )


# ==========================================
# CONNEXION
# ==========================================

def connexion(request):

    if request.method == 'POST':

        username = request.POST.get('username')
        password = request.POST.get('password')

        utilisateur = authenticate(
            request,
            username=username,
            password=password
        )

        if utilisateur is not None:
            login(request, utilisateur)

            messages.success(
                request,
                "Connexion réussie ! Bienvenue sur KaayJoob."
            )

            return redirect('accueil')

        messages.error(
            request,
            "Identifiant ou mot de passe incorrect."
        )

    return render(
        request,
        'utilisateurs/connexion.html'
    )


# ==========================================
# DÉCONNEXION
# ==========================================

@login_required
def deconnexion(request):

    logout(request)
    return redirect('connexion')


# ==========================================
# ACCUEIL
# ==========================================

@login_required
def accueil(request):

    notifications_non_lues = Notification.objects.filter(
        utilisateur=request.user,
        lu=False
    ).count()

    return render(
        request,
        'utilisateurs/accueil.html',
        {
            'utilisateur': request.user,
            'notifications_non_lues': notifications_non_lues
        }
    )


# ==========================================
# ESPACE ÉTUDIANT
# ==========================================

@login_required
def espace_etudiant(request):

    if request.user.role != 'ETUDIANT':
        return redirect('accueil')

    candidatures = Candidature.objects.filter(
        etudiant=request.user
    )

    notifications = Notification.objects.filter(
        utilisateur=request.user
    ).order_by('-date_creation')[:5]

    context = {
        'total_candidatures': candidatures.count(),
        'candidatures_acceptees': candidatures.filter(
            statut='ACCEPTEE'
        ).count(),
        'candidatures_en_attente': candidatures.filter(
            statut='EN_ATTENTE'
        ).count(),
        'candidatures_refusees': candidatures.filter(
            statut='REFUSEE'
        ).count(),
        'notifications': notifications,
    }

    return render(
        request,
        'utilisateurs/espace_etudiant.html',
        context
    )


# ==========================================
# PROFIL PROFESSIONNEL ÉTUDIANT
# ==========================================

@login_required
def mon_profil_professionnel(request):

    if request.user.role != 'ETUDIANT':
        messages.error(
            request,
            "Accès réservé aux étudiants."
        )
        return redirect('accueil')

    profil, created = ProfilEtudiant.objects.get_or_create(
        utilisateur=request.user,
        defaults={
            'prenom': request.user.first_name or request.user.username,
            'nom': request.user.last_name or '',
            'formation': '',
            'niveau_etude': '',
        }
    )

    if request.method == 'POST':

        # Informations personnelles
        profil.prenom = request.POST.get('prenom', '')
        profil.nom = request.POST.get('nom', '')
        profil.formation = request.POST.get('formation', '')
        profil.niveau_etude = request.POST.get('niveau_etude', '')
        profil.adresse = request.POST.get('adresse', '')
        profil.biographie = request.POST.get('biographie', '')

        # Compétences et expériences
        profil.competences = request.POST.get('competences', '')
        profil.experiences = request.POST.get('experiences', '')
        profil.langues = request.POST.get('langues', '')

        # Liens professionnels
        profil.linkedin = request.POST.get('linkedin', '')
        profil.portfolio = request.POST.get('portfolio', '')

        # Photo de profil
        if request.FILES.get('photo'):
            profil.photo = request.FILES['photo']

        # CV
        if request.FILES.get('cv'):
            profil.cv = request.FILES['cv']

        # Lettre de motivation
        if request.FILES.get('lettre_motivation'):
            profil.lettre_motivation = request.FILES[
                'lettre_motivation'
            ]

        profil.save()

        messages.success(
            request,
            "Votre profil professionnel a été enregistré avec succès !"
        )

        return redirect('mon_profil_professionnel')

    return render(
        request,
        'utilisateurs/mon_profil_professionnel.html',
        {'profil': profil}
    )
    if request.method == 'POST':

        profil.prenom = request.POST.get('prenom', '')
        profil.nom = request.POST.get('nom', '')
        profil.formation = request.POST.get('formation', '')
        profil.niveau_etude = request.POST.get('niveau_etude', '')
        profil.adresse = request.POST.get('adresse', '')
        profil.biographie = request.POST.get('biographie', '')

        profil.competences = request.POST.get('competences', '')
        profil.experiences = request.POST.get('experiences', '')
        profil.langues = request.POST.get('langues', '')

        profil.linkedin = request.POST.get('linkedin', '')
        profil.portfolio = request.POST.get('portfolio', '')

        if request.FILES.get('cv'):
            profil.cv = request.FILES['cv']

        if request.FILES.get('lettre_motivation'):
            profil.lettre_motivation = request.FILES[
                'lettre_motivation'
            ]

        profil.save()

        messages.success(
            request,
            "Votre profil professionnel a été enregistré avec succès !"
        )

        return redirect('mon_profil_professionnel')

    return render(
        request,
        'utilisateurs/mon_profil_professionnel.html',
        {'profil': profil}
    )


# ==========================================
# LISTE ET RECHERCHE DES PROFILS ÉTUDIANTS
# ==========================================

@login_required
def liste_profils_etudiants(request):

    if request.user.role != 'ENTREPRISE':
        messages.error(
            request,
            "Accès réservé aux entreprises."
        )
        return redirect('accueil')

    profils = ProfilEtudiant.objects.select_related(
        'utilisateur'
    ).all()

    recherche = request.GET.get(
        'recherche', ''
    ).strip()

    formation = request.GET.get(
        'formation', ''
    ).strip()

    niveau = request.GET.get(
        'niveau', ''
    ).strip()

    competence = request.GET.get(
        'competence', ''
    ).strip()

    # Recherche par prénom ou nom
    if recherche:
        profils = profils.filter(
            Q(prenom__icontains=recherche) |
            Q(nom__icontains=recherche)
        )

    # Filtrage par formation
    if formation:
        profils = profils.filter(
            formation__icontains=formation
        )

    # Filtrage par niveau d'études
    if niveau:
        profils = profils.filter(
            niveau_etude__icontains=niveau
        )

    # Filtrage par compétences
    if competence:
        profils = profils.filter(
            competences__icontains=competence
        )

    profils = profils.order_by('nom', 'prenom')

    # Formations disponibles
    formations = ProfilEtudiant.objects.exclude(
        formation=''
    ).values_list(
        'formation',
        flat=True
    ).distinct().order_by('formation')

    # Niveaux disponibles
    niveaux = ProfilEtudiant.objects.exclude(
        niveau_etude=''
    ).values_list(
        'niveau_etude',
        flat=True
    ).distinct().order_by('niveau_etude')

    context = {
        'profils': profils,
        'formations': formations,
        'niveaux': niveaux,
        'recherche': recherche,
        'formation_selectionnee': formation,
        'niveau_selectionne': niveau,
        'competence_selectionnee': competence,
    }

    return render(
        request,
        'utilisateurs/liste_profils_etudiants.html',
        context
    )


# ==========================================
# DÉTAIL DU PROFIL ÉTUDIANT
# ==========================================

@login_required
def detail_profil_etudiant(request, profil_id):

    if request.user.role != 'ENTREPRISE':
        messages.error(
            request,
            "Accès réservé aux entreprises."
        )
        return redirect('accueil')

    profil = get_object_or_404(
        ProfilEtudiant,
        id=profil_id
    )

    return render(
        request,
        'utilisateurs/detail_profil_etudiant.html',
        {'profil': profil}
    )


# ==========================================
# TÉLÉCHARGEMENT DES DOCUMENTS
# ==========================================

@login_required
def telecharger_document_profil(
    request,
    profil_id,
    type_document
):

    # Vérifier le rôle
    if request.user.role != 'ENTREPRISE':
        messages.error(
            request,
            "Accès réservé aux entreprises."
        )
        return redirect('accueil')

    # Récupérer le profil
    profil = get_object_or_404(
        ProfilEtudiant,
        id=profil_id
    )

    # Documents autorisés
    documents = {
        'cv': profil.cv,
        'lettre_motivation': profil.lettre_motivation,
    }

    fichier = documents.get(type_document)

    if not fichier:
        raise Http404("Document introuvable.")

    try:
        fichier_ouvert = fichier.open('rb')

    except (FileNotFoundError, OSError):
        raise Http404("Le fichier demandé est indisponible.")

    return FileResponse(
        fichier_ouvert,
        as_attachment=True,
        filename=Path(fichier.name).name
    )
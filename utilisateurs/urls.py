from django.urls import path
from . import views

urlpatterns = [
    path('inscription/', views.inscription, name='inscription'),

    path('connexion/', views.connexion, name='connexion'),

    path('deconnexion/', views.deconnexion, name='deconnexion'),

    path('', views.accueil, name='accueil'),

    path(
        'espace-etudiant/',
        views.espace_etudiant,
        name='espace_etudiant'
    ),

    path(
       'mon-profil-professionnel/',
        views.mon_profil_professionnel,
        name='mon_profil_professionnel'

    ),

    path(
    'profils-etudiants/',
    views.liste_profils_etudiants,
    name='liste_profils_etudiants'
),

path(
    'profil-etudiant/<int:profil_id>/',
    views.detail_profil_etudiant,
    name='detail_profil_etudiant'
),

    path(
    'tableau-de-bord-entreprise/',
    views.tableau_de_bord_entreprise,
    name='tableau_de_bord_entreprise'
),

path(
    'profil-etudiant/<int:profil_id>/document/<str:type_document>/',
    views.telecharger_document_profil,
    name='telecharger_document_profil'
),


]
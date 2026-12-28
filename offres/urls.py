from django.urls import path
from . import views

urlpatterns = [
    path('', views.liste_offres, name='liste_offres'),
    path('publier/', views.publier_offre, name='publier_offre'),
]
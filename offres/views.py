from django.shortcuts import render, redirect
from django.contrib.auth.decorators import login_required
from django.utils import timezone

from .models import OffreEmploi
from .forms import OffreEmploiForm


@login_required
def liste_offres(request):
    offres = OffreEmploi.objects.filter(
        active=True,
        date_limite__gte=timezone.now().date()
    ).order_by('-date_publication')

    return render(
        request,
        'offres/liste_offres.html',
        {'offres': offres}
    )


@login_required
def publier_offre(request):

    if request.user.role != 'ENTREPRISE':
        return redirect('accueil')

    if request.method == 'POST':
        form = OffreEmploiForm(request.POST)

        if form.is_valid():
            offre = form.save(commit=False)
            offre.entreprise = request.user
            offre.save()

            return redirect('liste_offres')

    else:
        form = OffreEmploiForm()

    return render(
        request,
        'offres/publier_offre.html',
        {'form': form}
    )
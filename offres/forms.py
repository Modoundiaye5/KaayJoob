from django import forms
from .models import OffreEmploi


class OffreEmploiForm(forms.ModelForm):

    class Meta:
        model = OffreEmploi

        fields = [
            'titre',
            'description',
            'type_contrat',
            'localisation',
            'date_limite',
        ]

        widgets = {
            'titre': forms.TextInput(attrs={
                'class': 'form-control',
                'placeholder': "Titre du poste"
            }),

            'description': forms.Textarea(attrs={
                'class': 'form-control',
                'rows': 5,
                'placeholder': "Description du poste"
            }),

            'type_contrat': forms.Select(attrs={
                'class': 'form-control'
            }),

            'localisation': forms.TextInput(attrs={
                'class': 'form-control',
                'placeholder': "Ville ou région"
            }),

            'date_limite': forms.DateInput(attrs={
                'class': 'form-control',
                'type': 'date'
            }),
        }
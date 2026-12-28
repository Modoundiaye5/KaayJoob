from django import forms
from django.contrib.auth.forms import UserCreationForm
from .models import Utilisateur


class InscriptionForm(UserCreationForm):

    role = forms.ChoiceField(
        choices=[
            ('ETUDIANT', 'Étudiant'),
            ('ENTREPRISE', 'Entreprise'),
        ],
        label="Type de compte"
    )

    class Meta:
        model = Utilisateur
        fields = ('username', 'email', 'role')

        labels = {
            'username': "Nom d'utilisateur",
            'email': "Adresse e-mail",
        }

        help_texts = {
            'username': "150 caractères maximum. Lettres, chiffres et @/./+/-/_ uniquement.",
        }

        error_messages = {
            'username': {
                'required': "Le nom d'utilisateur est obligatoire.",
            },
            'email': {
                'required': "L'adresse e-mail est obligatoire.",
            },
        }

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)

        self.fields['password1'].label = "Mot de passe"
        self.fields['password2'].label = "Confirmer le mot de passe"
        self.fields['password2'].help_text = (
            "Saisissez le même mot de passe pour confirmation."
        )
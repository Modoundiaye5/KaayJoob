"""
Django settings for config project.
KaayJoob - Plateforme de gestion des candidatures
"""

from pathlib import Path
import os
from dotenv import load_dotenv


# ==================================================
# CHEMINS DU PROJET
# ==================================================

BASE_DIR = Path(__file__).resolve().parent.parent


# ==================================================
# VARIABLES D'ENVIRONNEMENT
# ==================================================

load_dotenv(BASE_DIR / ".env")


# ==================================================
# SECURITE
# ==================================================

SECRET_KEY = os.getenv("DJANGO_SECRET_KEY")

if not SECRET_KEY:
    raise RuntimeError(
        "DJANGO_SECRET_KEY est absente du fichier .env"
    )

DEBUG = os.getenv("DJANGO_DEBUG", "False").lower() == "true"

ALLOWED_HOSTS = [
    host.strip()
    for host in os.getenv(
        "DJANGO_ALLOWED_HOSTS",
        "127.0.0.1,localhost"
    ).split(",")
    if host.strip()
]


# ==================================================
# APPLICATIONS
# ==================================================

INSTALLED_APPS = [
    'django.contrib.admin',
    'django.contrib.auth',
    'django.contrib.contenttypes',
    'django.contrib.sessions',
    'django.contrib.messages',
    'django.contrib.staticfiles',

    'utilisateurs',
    'offres',
    'candidatures',
]


# ==================================================
# MIDDLEWARE
# ==================================================

MIDDLEWARE = [
    'django.middleware.security.SecurityMiddleware',
    'django.contrib.sessions.middleware.SessionMiddleware',
    'django.middleware.common.CommonMiddleware',
    'django.middleware.csrf.CsrfViewMiddleware',
    'django.contrib.auth.middleware.AuthenticationMiddleware',
    'django.contrib.messages.middleware.MessageMiddleware',
    'django.middleware.clickjacking.XFrameOptionsMiddleware',
]


# ==================================================
# CONFIGURATION URL
# ==================================================

ROOT_URLCONF = 'config.urls'


# ==================================================
# TEMPLATES
# ==================================================

TEMPLATES = [
    {
        'BACKEND': 'django.template.backends.django.DjangoTemplates',

        'DIRS': [BASE_DIR / 'templates'],

        'APP_DIRS': True,

        'OPTIONS': {
            'context_processors': [
                'django.template.context_processors.debug',
                'django.template.context_processors.request',
                'django.contrib.auth.context_processors.auth',
                'django.contrib.messages.context_processors.messages',
                'candidatures.context_processors.compteurs_utilisateur',
            ],
        },
    },
]


# ==================================================
# WSGI
# ==================================================

WSGI_APPLICATION = 'config.wsgi.application'


# ==================================================
# BASE DE DONNEES MARIADB
# ==================================================

DATABASES = {
    'default': {
        'ENGINE': 'django.db.backends.mysql',

        'NAME': os.getenv('DB_NAME', 'kaayjoob_db'),

        'USER': os.getenv('DB_USER', 'root'),

        'PASSWORD': os.getenv('DB_PASSWORD', ''),

        'HOST': os.getenv('DB_HOST', '127.0.0.1'),

        'PORT': os.getenv('DB_PORT', '3306'),

        'OPTIONS': {
            'charset': 'utf8mb4',
            'init_command': "SET sql_mode='STRICT_TRANS_TABLES'",
        },
    }
}


# ==================================================
# VALIDATION DES MOTS DE PASSE
# ==================================================

AUTH_PASSWORD_VALIDATORS = [
    {
        'NAME':
        'django.contrib.auth.password_validation.UserAttributeSimilarityValidator',
    },
    {
        'NAME':
        'django.contrib.auth.password_validation.MinimumLengthValidator',
    },
    {
        'NAME':
        'django.contrib.auth.password_validation.CommonPasswordValidator',
    },
    {
        'NAME':
        'django.contrib.auth.password_validation.NumericPasswordValidator',
    },
]


# ==================================================
# LANGUE ET HEURE
# ==================================================

LANGUAGE_CODE = 'fr-fr'

TIME_ZONE = 'Africa/Dakar'

USE_I18N = True

USE_TZ = True


# ==================================================
# FICHIERS STATIQUES
# ==================================================

STATIC_URL = '/static/'

STATICFILES_DIRS = [
    BASE_DIR / 'static',
]

STATIC_ROOT = BASE_DIR / 'staticfiles'


# ==================================================
# EMAIL
# ==================================================

EMAIL_BACKEND = (
    'django.core.mail.backends.console.EmailBackend'
)


# ==================================================
# UTILISATEUR PERSONNALISE
# ==================================================

AUTH_USER_MODEL = 'utilisateurs.Utilisateur'


# ==================================================
# CONNEXION ET DECONNEXION
# ==================================================

LOGIN_URL = 'connexion'

LOGIN_REDIRECT_URL = 'accueil'

LOGOUT_REDIRECT_URL = 'connexion'


# ==================================================
# FICHIERS MEDIA
# ==================================================

MEDIA_URL = '/media/'

MEDIA_ROOT = BASE_DIR / 'media'
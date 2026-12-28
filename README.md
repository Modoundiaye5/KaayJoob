KaayJoob

KaayJoob est une plateforme web de gestion des candidatures et de
mise en relation entre étudiants à la recherche d’opportunités
professionnelles et entreprises qui recrutent.

> **Slogan :** Trouvez votre emploi, construisez votre avenir.

Présentation

La plateforme propose trois espaces selon le rôle de l’utilisateur :

• Étudiant : consulter les offres d’emploi, déposer des
candidatures, gérer son profil, ses messages et ses notifications.
• Entreprise : publier des offres, consulter les candidatures
reçues et échanger avec les étudiants.
• Administrateur : administrer la plateforme et ses utilisateurs.

Technologies

• Python 3.14.7
• Django 6.1.3
• MariaDB 10.11.16
• XAMPP et phpMyAdmin
• mysqlclient 2.3.2
• HTML, CSS et JavaScript

Fonctionnalités principales

• Authentification et gestion des rôles (étudiant, entreprise,
administrateur).
• Profils étudiants et entreprises.
• Publication et consultation des offres d’emploi.
• Dépôt et suivi des candidatures.
• Gestion des candidatures reçues par les entreprises.
• Messagerie entre entreprises et étudiants.
• Notifications.
• Administration Django.

Structure du projet

Les principaux dossiers et fichiers sont organisés ainsi :

gestion_candidatures/
├── candidatures/
├── config/
├── offres/
├── utilisateurs/
├── media/
├── static/
├── templates/
├── manage.py
└── db.sqlite3                 # ancienne base SQLite conservée en sauvegarde

La base actuellement configurée pour le développement est MariaDB, dans
la base kaayjoob_db.

Prérequis

• Windows (instructions de développement ci-dessous adaptées à
Windows).
• Python installé.
• XAMPP avec le service MySQL/MariaDB démarré.
• Le projet présent localement.

Installation et lancement en développement

Ouvrir un terminal dans le dossier du projet :

cd C:\Users\satou\gestion_candidatures

Installer le pilote MariaDB utilisé par Django :

python -m pip install mysqlclient

Vérifier la configuration de la base dans config/settings.py. Exemple
de configuration locale XAMPP :

DATABASES = {
    'default': {
        'ENGINE': 'django.db.backends.mysql',
        'NAME': 'kaayjoob_db',
        'USER': 'root',
        'PASSWORD': '',
        'HOST': '127.0.0.1',
        'PORT': '3306',
        'OPTIONS': {
            'charset': 'utf8mb4',
            'init_command': "SET sql_mode='STRICT_TRANS_TABLES'",
        },
    }
}

> Cette configuration sans mot de passe est uniquement un exemple de
> développement local XAMPP. Ne pas l’utiliser telle quelle en
> production. Utiliser un compte de base de données dédié, un mot de
> passe fort et des variables d’environnement.

Appliquer les migrations :

python manage.py migrate

Vérifier le projet :

python manage.py check

Démarrer le serveur local :

python manage.py runserver 8001

Puis ouvrir :

• Site : http://127.0.0.1:8001/
• Administration Django : http://127.0.0.1:8001/admin/

Le serveur intégré de Django est destiné au développement, pas à la
production.

Accès depuis un téléphone sur le réseau local

Pour un test sur le même réseau local :

1. Connecter l’ordinateur et le téléphone au même réseau.
2. Configurer ALLOWED_HOSTS dans config/settings.py avec l’adresse
IP locale de l’ordinateur et les hôtes nécessaires.
3. Démarrer le serveur de développement en écoutant sur le réseau :

python manage.py runserver 0.0.0.0:8001

4. Sur le téléphone, ouvrir
http://ADRESSE-IP-LOCALE-DE-L-ORDINATEUR:8001/.

Cette méthode est destinée aux tests locaux. Pour un accès depuis
Internet, déployer l’application sur un hébergement adapté et configurer
HTTPS, les hôtes autorisés, les secrets et la base de données de
production.

Base de données et migration

Le projet a été transféré de SQLite vers MariaDB.

Éléments de sauvegarde/export créés pendant la migration :

• db_sauvegarde_avant_mariadb.sqlite3 : copie de sauvegarde SQLite.
• kaayjoob_data.json : export des données Django.
• kaayjoob_data_sauvegarde.json : copie du fichier d’export.

L’importation du jeu de données dans MariaDB a indiqué :

Installed 49 object(s) from 1 fixture(s)

Conserver ces sauvegardes dans un emplacement sûr. Elles ne remplacent
pas une stratégie régulière de sauvegarde de MariaDB.

Commandes utiles

python manage.py check
python manage.py makemigrations
python manage.py migrate
python manage.py createsuperuser
python manage.py runserver 8001

État du projet

D’après les tests effectués pendant le développement :

• La connexion à MariaDB a été établie.
• Les migrations Django ont été appliquées.
• 49 objets ont été importés depuis l’export SQLite.
• Les principales pages de la plateforme ont été testées.
• L’accès administrateur avec le compte existant Ndiaye a été
vérifié.

Le déploiement public sur Internet et la configuration de production
restent à réaliser.

Sécurité

Avant toute mise en production :

• définir DEBUG = False ;
• configurer précisément ALLOWED_HOSTS ;
• protéger SECRET_KEY et les identifiants de base de données avec
des variables d’environnement ;
• utiliser un compte MariaDB dédié, avec des permissions limitées ;
• activer HTTPS ;
• configurer les fichiers statiques et médias ;
• mettre en place des sauvegardes régulières ;
• utiliser un serveur WSGI ou ASGI de production.

────────

Projet : KaayJoob
Slogan : Trouvez votre emploi, construisez votre avenir.
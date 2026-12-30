# EcoReno

Application de gestion de demandes de rénovation écologique : API REST (Django REST Framework) et interface web simple pour suivre les demandes d'un client (nom, budget, description, impact estimé, statut).

## Prérequis

- Python 3.14+
- pip

## Installation

```bash
python -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
python manage.py migrate
```
Sous Windows (invite de commandes), remplacer la ligne `source` par :

```bat
.venv\Scripts\activate
```

## Fonctionnalités

- Créer une demande de rénovation
- Filtrer les demandes par statut
- Modifier le statut d'une demande
- Supprimer une demande (administrateurs uniquement)

Pour créer un compte administrateur : `python manage.py createsuperuser`, puis se connecter sur `/admin/`.

Limite connue : le bouton « Supprimer » est visible par tous, mais la suppression est refusée aux utilisateurs non administrateurs.

## Lancement

```bash
python manage.py runserver
```

L'application est disponible sur http://localhost:8000/ et l'API sur http://localhost:8000/api/demandes/.

## Tests

```bash
python manage.py test
```

## Stack technique

- Python 3.14
- Django 6.x + Django REST Framework
- SQLite

## Structure du projet

- `ecoreno/` : configuration du projet Django (settings, urls, WSGI/ASGI)
- `demandes/` : application métier (modèles, serializers, vues, tests)
- `templates/index.html` : interface web

## API Endpoints

| Méthode | Endpoint | Description |
| --- | --- | --- |
| GET | `/api/demandes/` | Liste des demandes |
| POST | `/api/demandes/` | Création d'une demande |
| GET | `/api/demandes/{id}/` | Détail d'une demande |
| PUT | `/api/demandes/{id}/` | Mise à jour d'une demande |
| DELETE | `/api/demandes/{id}/` | Suppression d'une demande (administrateur) |

## Conventions Git

- Une branche par sujet : `feature/…`, `fix/…`, `docs/…`
- Messages de commit en anglais, préfixés par `feat:`, `fix:` ou `docs:`
- Fusion dans `main` par pull request

## Licence

Usage interne.
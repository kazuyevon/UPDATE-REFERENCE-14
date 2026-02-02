# Mise à jour des Références de Commande

## Problématique Métier

Ce projet répond à un défi de synchronisation entre deux environnements techniques distincts chez un de nos partenaires :
1. **Source de Données** : Des fichiers CSV sont déposés sur un serveur FTP par une équipe dédiée.
2. **Consommation des Données** : Une API de commande, développée par une autre équipe, utilise ces données pour le traitement des ordres.

**Le problème** : Les deux équipes n'utilisent pas toujours les mêmes conventions de formatage. Par exemple, certains symboles comme les points de suspension (`…`) sont écrits différemment dans les CSV par rapport à ce que l'API de commande attend (`...`). De même, les racines de configuration (`SET_ROOT`) peuvent varier selon le format du produit sans être automatiquement mises à jour.

Ce projet fournit une suite de scripts "ponts" qui automatisent la correction et l'harmonisation de ces données via l'API.

## Scripts Principaux

- **`update-reference-MAINPRICE-op.py`** : Met à jour les prix principaux et corrige les snippets XML (nettoyage des caractères spéciaux).
- **`update-reference-SETCFG-op.py`** : Automatise la mise à jour des racines de configuration en fonction de la taille et de la référence du produit extraite du CSV.
- **`login_ing.py`** : Module centralisé pour l'authentification API (utilisé par tous les scripts).

## Installation

```bash
pip install -r requirements.txt
```

## Utilisation

Assurez-vous que le fichier `bro_op_set_cfg.csv` est présent à la racine avant de lancer les scripts. Les identifiants de connexion doivent être configurés via `login_ing.py`.

```bash
python update-reference-MAINPRICE-op.py
python update-reference-SETCFG-op.py
```

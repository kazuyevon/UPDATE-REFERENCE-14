"""
Ce script permet de mettre à jour le champ SET_ROOT pour une liste de produits fournie dans un fichier CSV.
Le traitement automatise le calcul du nouveau SET_ROOT en fonction de la référence du produit.
"""

import requests
import time
import csv
import sys
import os
from datetime import datetime
import json
from login_ing import get_login 

# Récupération des identifiants de connexion (API Key et Bearer Token) via le module centralisé login_ing
headers = get_login()
if headers is None:
    # Si l'authentification échoue, on affiche un message et on arrête le script
    input("Problème de login. Appuyez sur Entrée pour quitter...")
    sys.exit()

# Configuration du fichier CSV source et de la version de la table
file_csv = "bro_op_set_cfg.csv"
version_table = 28

# Mise à jour des en-têtes pour spécifier le format JSON
headers.update({'Content-Type': 'application/json'})

# Liste pour stocker les références extraites du CSV
list_references = []

# Lecture du fichier CSV pour récupérer les ART_ID (références produits)
with open(file_csv, mode='r', encoding='utf-8') as csvfile:
    csv_reader = csv.DictReader(csvfile)
    for row in csv_reader:
        ref = row['ART_ID']
        list_references.append(ref)

# Nettoyage de l'en-tête CSV si présent dans les données
if "ART_ID" in list_references[0]:
    list_references.pop(0)

# Traitement de chaque référence pour mise à jour
for reference in list_references:
    print(f"Traitement de la référence : {reference}")
    
    # Calcul de la taille/format à partir de la référence (extraction entre les préfixes)
    size = reference.split(" ")[0].replace("03PBR", "").replace("44", "")
    
    # Formatage de la référence pour l'URL
    reference_search = reference.replace(" ", "+")
    
    # URL de recherche de la configuration du produit (SETCFG)
    url_reference = f"https://api.imprimerie-europeenne.com/v1/workshop/online-printer-setcfg?page=1&limit=10000&order=-ART_ID&search={reference_search}&version={str(version_table)}"
    response_product = requests.get(url_reference,headers=headers)
    response_product_datas =  response_product.json()["data"]
    
    # Parcours des résultats de configuration retournés
    for response_product_data in response_product_datas:
        id = response_product_data['id']
        set_id = response_product_data['SET_ID']
        set_root = response_product_data['SET_ROOT']
        
        # Condition spécifique : si le set_root contient "03ZBR" et que le set_id contient "UU"
        if "03ZBR" in set_root and "UU" in set_id:
            # Construction du nouveau SET_ROOT basé sur la taille calculée
            new_set_root = f"03ZBR{size}44U"
            json_data = {"SET_ROOT" : new_set_root}
            print(f"Mise à jour SET_ROOT : {set_root} -> {new_set_root}")
            
            # Envoi de la mise à jour via une requête PUT
            url_update = f"https://api.imprimerie-europeenne.com/v1/workshop/online-printer-setcfg/{id}"
            json_str = json.dumps(json_data)
            response_update = requests.put(url_update,headers=headers,data=json_str)
            
            # Pause manuelle pour une référence spécifique pour vérification
            if reference == "03PBRA544+90+60":
                input("Pause pour vérification. Appuyez sur Entrée pour continuer...")

        


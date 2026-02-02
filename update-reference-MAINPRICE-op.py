"""
Ce script permet de mettre à jour les informations de prix principaux (MAIN PRICE) pour un produit spécifique
sur l'API de l'Imprimerie Européenne. Il permet notamment de corriger des caractères spéciaux dans le 
XMLSNIPPET ou de modifier le CATINDEX.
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

# Référence du produit à rechercher et mettre à jour
reference = "03PMFA444 C28"

# Définit le champ à modifier : "xmlsnippet" pour corriger les caractères ou "catindex" pour changer l'index
champs_a_changer = "xmlsnippet"
# champs_a_changer = "catindex"
    
# Formatage de la référence pour l'URL (remplacement des espaces par des +)
reference = reference.replace(" ", "+")

# URL de recherche du produit via l'API
url_reference = f"https://api.imprimerie-europeenne.com/v1/workshop/online-printer-art-main-price?page=1&limit=10000&order=-ART_ID&search={reference}&version={str(version_table)}"
response_product = requests.get(url_reference,headers=headers)
response_product_datas =  response_product.json()["data"]

# Parcours des résultats retournés par la recherche
for response_product_data in response_product_datas:
    id = response_product_data['id']
    catindex = response_product_data['CATINDEX']
    art_id = response_product_data['ART_ID']
    max_qty = response_product_data['MAX_QTY']
    net_op = response_product_data['NET']
    link_op = response_product_data['LINK']
    xmlsnippet = response_product_data['XMLSNIPPET']
    
    # Cas de modification du XMLSNIPPET : correction du caractère spécial "…" vers "..."
    if champs_a_changer == "xmlsnippet" and "…" in xmlsnippet:
        new_xmlsnippet = xmlsnippet.replace("…", "...")
        json_data = {"XMLSNIPPET" : new_xmlsnippet}
        print(f"Mise à jour XMLSNIPPET : {xmlsnippet} -> {new_xmlsnippet}")
        
        # Envoi de la mise à jour via une requête PUT
        url_update = f"https://api.imprimerie-europeenne.com/v1/workshop/online-printer-art-main-price/{id}"
        json_str = json.dumps(json_data)
        response_update = requests.put(url_update,headers=headers,data=json_str)
    
    # Cas de modification du CATINDEX et du LINK associé
    elif champs_a_changer == "catindex":
        new_catindex = catindex.replace("","") # Logique de remplacement personnalisable
        new_link_op = link_op.replace(catindex, "") # Mise à jour du lien en fonction de l'index
        json_data = {"CATINDEX" : new_catindex, "LINK" : new_link_op}
        print(f"Mise à jour CATINDEX : {catindex} -> {new_link_op}")
        print(f"Mise à jour LINK : {link_op} -> {new_catindex}")
        
        # Envoi de la mise à jour via une requête PUT
        url_update = f"https://api.imprimerie-europeenne.com/v1/workshop/online-printer-art-main-price/{id}"
        json_str = json.dumps(json_data)
        response_update = requests.put(url_update,headers=headers,data=json_str)

input("Appuyer sur Entrer pour quitter")
        

            
    

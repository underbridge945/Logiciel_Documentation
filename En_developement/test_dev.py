#Importation des modules.
import os
from pathlib import Path
import json
from modules_dev.affichage_dev import affichage_json, verif_fiche_in_dict, affichage_fiches, affichage_ls
from modules_dev.navigation_json_dev import back_exit, fiches
from modules_dev.modif_json_dev import creation_dict, creation_fiche, modif_dict
from modules_dev.erreurs_dev import dictnotfound


repertoires_reserves = ['_fconfig', '_chemindict', '_repertoire']
caracteres_interdits = ['/', '"', "'", '!', '?', '*']
commandes_reserves = {
                    'nf': "Créer une fiche",
                    'nd': "créer un nouveau dictionnaire", 
                    'ls': "Affiches le contenu du lecteur actuel, et le contenu de ses redirections" , 
                    'back' : "Retour en arrière",
                    'exit' : "Quitter le programme",
                    'f' : "Afficher les fiches disponibles",
                    'modif' : 'modifier un dictionnaire'
                    }

#Conversion du dictionnaire en liste pour qu'il soit utilisable en concaténation avec les autres listes.
def key_cmd_rsvr(dict):
    liste = []
    for x in dict:
          liste.append(x)
    return liste

key_cmd_rsv=key_cmd_rsvr(commandes_reserves)
          
contenu_reserve = (key_cmd_rsv + repertoires_reserves)

#Redéfinition du répertoire de travail.
RTR = Path(__file__).parent.resolve()
os.chdir(RTR)
print(os.getcwd())

#initialisation de l'historique et de la variable ancien_lecteur.
historique = []
ancien_lecteur = None
chemin_lecteurjson = Path(RTR/"json"/"exempleindex.json")

#Ouverture du dictionnaire de navigation
with open(RTR/chemin_lecteurjson, 'r', encoding='utf-8') as f:
    lecteurjson = json.load(f)

    #Définition du lecteur de naviation.
    #lecteur_actuel = dictionnaire dans lequel l'utilisateur se trouve.
    lecteur_actuel = lecteurjson

    #Initialisation du chemin du lecteur.
    chemin_dict = lecteur_actuel['_chemindict']

#Début de la navigation.
while True:

    #Affichage du menu et vérification de la présence de fiches dans le lecteur actuel.
    affichage_json(lecteur_actuel, chemin_dict)
    verif_fiche_in_dict(lecteur_actuel)

    #Choix de l'utilisateur.
    user_selection = input(f"\n{chemin_dict}: ").strip().lower().replace(' ','_')

    #L'utilisateur saisit "f"
    if user_selection.lower() == 'f':
        fiches(lecteur_actuel)
        continue

    #L'utilisateur saisit "ls".
    elif user_selection == 'ls':
        affichage_ls(lecteur_actuel)
        continue

    #L'utilisateur saisit "nd".
    elif user_selection == 'nd':
         creation_dict(lecteur_actuel, ancien_lecteur, lecteurjson, chemin_dict, chemin_lecteurjson, contenu_reserve, caracteres_interdits )
         continue

    #L'utilisateur saisit "nf".
    elif user_selection == 'nf':
        creation_fiche(lecteurjson,lecteur_actuel,ancien_lecteur, RTR, chemin_dict, caracteres_interdits, chemin_lecteurjson)
        continue

    elif user_selection == 'modif':
         modif_dict(RTR, chemin_lecteurjson, lecteur_actuel, lecteurjson, repertoires_reserves, caracteres_interdits, chemin_dict)
         
         
    #L'utilisateur saisit back ou exit.
    elif user_selection in ('exit', 'back'):
        if user_selection == 'back' and not historique:
            print("Erreur// Retour en arrière impossible.")
            continue
        else:
            lecteur_actuel = back_exit(user_selection, historique, lecteur_actuel)
            if historique:
                 ancien_lecteur = historique[-1]
            else:
                 ancien_lecteur = None
            chemin_dict = f"{lecteur_actuel['_chemindict']}"
            continue

    #L'utilisateur saisit un lecteur vers lequel naviguer.

    #Vérification de la présence du lecteur selectionné dans les lecteurs naviguables.
    elif user_selection in lecteur_actuel and isinstance(lecteur_actuel[user_selection], dict):
            #Restriction de l'entrée dans _fcconfig
            if user_selection == "_fconfig":
                print("Accès refusé")
                continue
            #Le lecteur actuel est transféré vers dans ancien_lecteur avant le changement de lecteur.
            ancien_lecteur = lecteur_actuel
            #Le lecteur actuel est répertorié dans l'historique avant la changement de lecteur.
            historique.append(lecteur_actuel)
            #Définition du nouveau lecteur de navigation.
            lecteur_actuel = lecteur_actuel[user_selection]
            #Définition du nouveau chemin de dictionnaire après vérification d'un chemin.
            if  "_chemindict" in lecteur_actuel:
                chemin_dict = f'{lecteur_actuel['_chemindict']}'
                
            continue
    
    #Erreur si le choix de l'utilisateur n'est pas reconnu.
    else:
            dictnotfound()
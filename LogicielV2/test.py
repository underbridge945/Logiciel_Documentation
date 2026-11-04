import os
from pathlib import Path
import json
from modules.affichage import affichage_json, verif_fiche_in_dict, affichage_fiches
from modules.navigation_json import back_exit, fiches
from modules.modif_json import ajout_dict, creation_fiche
from modules.erreurs import dictnotfound

commandes_reserve = ('nf', 'nd', 'ls', 'exit', 'f', "")
repertoire_reserve = ('_fconfig', '_chemindict', '_repertoire')
contenu_reserve = (commandes_reserve+repertoire_reserve)
RTR = Path(__file__).parent.resolve()
os.chdir(RTR)
print(os.getcwd())

historique = []
ancien_lecteur = None

with open("d:/LogicielV2/json/exempleindex.json", 'r', encoding='utf-8') as f:
    lecteurjson = json.load(f)
    lecteur_actuel = lecteurjson

    chemin_dict = lecteur_actuel['_chemindict']

while True:

    affichage_json(lecteur_actuel, chemin_dict)
    verif_fiche_in_dict(lecteur_actuel)

    user_selection = input(f"\n{chemin_dict}: ").strip().lower().replace(' ','_')

    if user_selection.lower() == 'f':
        fiches(lecteur_actuel)
        continue

    if user_selection == 'ls':
            for cle, contenu in lecteur_actuel.items():
                print(f"\n-- {cle} ///\n----------")

                if isinstance(contenu, dict):
                    for sous_cle, valeur in contenu.items():
                        if isinstance(valeur, dict):
                            print(f"-->{sous_cle}")
                        if isinstance(valeur, str):
                             print(f'{sous_cle} : {valeur}')
                else:
                    print(contenu)
            input('\n \nEntrée pour continuer')

            continue

    if user_selection == 'nd':
         ajout_dict(lecteur_actuel, ancien_lecteur, lecteurjson, chemin_dict, RTR, contenu_reserve )
         continue
    if user_selection == 'nf':
        creation_fiche(lecteurjson,lecteur_actuel,ancien_lecteur, RTR, chemin_dict, contenu_reserve)
        continue

    if user_selection in ('exit', 'back'):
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

    elif user_selection in lecteur_actuel and isinstance(lecteur_actuel[user_selection], dict):
            ancien_lecteur = lecteur_actuel
            historique.append(lecteur_actuel)
            lecteur_actuel = lecteur_actuel[user_selection]
            if  "_chemindict" in lecteur_actuel:
                chemin_dict = f'{lecteur_actuel['_chemindict']}'
                
            continue
    else:
            dictnotfound()


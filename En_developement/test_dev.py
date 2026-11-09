#Importation des modules.
import os
from pathlib import Path
import json
from modules_dev.affichage_dev import affichage_json, verif_fiche_in_dict, affichage_fiches, affichage_ls, affichage_cmd
from modules_dev.navigation_json_dev import back_exit, lecture_fiches, navigation_inter_dict
from modules_dev.modif_json_dev import creation_dict, creation_fiche, modif_dict
from modules_dev.erreurs_dev import GAE

#INITIALISATION DU PROGRAMME

#Redéfinition du répertoire de travail.
RTR = Path(__file__).parent.resolve()
os.chdir(RTR)
print(os.getcwd())

#Définition des commandes/répertoires
repertoires_reserves = ['_fconfig', '_repertoire']
caracteres_interdits = ['/', '"', "'", '!', '?', '*']
commandes = {
                    'nf': "Créer une fiche",
                    'nd': "Créer un nouveau dictionnaire", 
                    'ls': "Affiches le contenu du lecteur actuel, et le contenu de ses redirections" , 
                    'back' : "Retour en arrière",
                    'exit' : "Quitter le programme",
                    'f' : "Afficher les fiches disponibles",
                    'md' : 'Modifier/supprimer un dictionnaire',
                    'cmd' : 'Afficher les commandes du programme'
                    }

#Conversion du dictionnaire en liste pour qu'il soit utilisable en concaténation avec les autres listes.
key_cmd_rsv = []
for x in commandes:
    key_cmd_rsv.append(x)
          
contenu_reserve = (key_cmd_rsv + repertoires_reserves)


#initialisation de l'historique, du chemin du fichier json et de la variable ancien_lecteur.
historique = []
ancien_lecteur = None
chemin_lecteurjson = Path(RTR/"json"/"exempleindex.json")

#Ouverture du dictionnaire de navigation
with open(RTR/chemin_lecteurjson, 'r', encoding='utf-8') as f:
    lecteurjson = json.load(f)

#Définition du lecteur de naviation.
#lecteur_actuel = dictionnaire dans lequel l'utilisateur se trouve.
lecteur_actuel = lecteurjson

#Initialisation des variables de localisations.

chemin_dict_actuel = Path("S")
ancien_chemin_dict = ""
repertoire_actuel = lecteur_actuel["_repertoire"]
  

#LANCEMENT DU PROGRAMME

#Début de la navigation.
while True:

    #Affichage du menu et vérification de la présence de fiches dans le lecteur actuel.
    affichage_json(lecteur= lecteur_actuel,
                   chemindict= chemin_dict_actuel)
    
    verif_fiche_in_dict(lecteur= lecteur_actuel)

    #Choix de l'utilisateur.
    user_selection = input(f"{chemin_dict_actuel}: ").strip().lower().replace(' ','_')

    #L'utilisateur saisit "f"
    if user_selection.lower() == 'f':
        lecture_fiches(lecteur= lecteur_actuel)
        continue

    #L'utilisateur saisit "ls".
    elif user_selection == 'ls':
        affichage_ls(lecteur= lecteur_actuel)
        continue

    #l'utilisateur saisit "cmd":
    elif user_selection == "cmd":
         affichage_cmd(cmd= commandes)
         continue
         
    #L'utilisateur saisit "nd".
    elif user_selection == 'nd':
         creation_dict(lecteur= lecteur_actuel,
                       ancien_lecteur= ancien_lecteur,
                        lecteurracine= lecteurjson,
                         chemin_actuel= chemin_dict_actuel,
                          chemin_json= chemin_lecteurjson,
                           contenu_res= contenu_reserve,
                            car_intrd= caracteres_interdits
                            )
         continue

    #L'utilisateur saisit "nf".
    elif user_selection == 'nf':
        creation_fiche(lecteur_racine= lecteurjson,
                       lecteur= lecteur_actuel,
                        ancien_lecteur= ancien_lecteur,
                         rtr= RTR,
                          chemin_dict= chemin_dict_actuel,
                           car_int= caracteres_interdits,
                            chemin_json= chemin_lecteurjson,
                             contenu_res= contenu_reserve
                             )
        continue

    #L'utilisateur saisit "md."
    elif user_selection == 'md':
         modif_dict(rtr= RTR,
                    chemin_json= chemin_lecteurjson,
                     lecteur_actuel= lecteur_actuel,
                      lecteur_racine= lecteurjson,
                       repertoire_reserve= repertoires_reserves,
                        car_int= caracteres_interdits,
                         chemin_dict= chemin_dict_actuel,
                          ancien_lecteur= ancien_lecteur,
                            contenu_res=contenu_reserve)
         continue
         
         
    #L'utilisateur saisit back ou exit.
    elif user_selection in ('exit', 'back'):
        if user_selection == 'back' and not historique:
            GAE(erreur_a_afficher= "no_back")
            continue
        else:
            lecteur_actuel, chemin_dict_actuel = back_exit(user_selection, historique, lecteur_actuel, chemin_dict_actuel)
            if historique:
                 ancien_lecteur, ancien_chemin_dict = historique[-1]
            else:
                 ancien_lecteur, ancien_chemin_dict = None, None
            continue

    #L'utilisateur saisit un lecteur vers lequel naviguer.
    (
    lecteur_actuel,
      ancien_lecteur,
        chemin_dict_actuel,
          ancien_chemin_dict,
            repertoire_actuel
            ) = navigation_inter_dict(
                    user_selection= user_selection,
                        ancien_lecteur= ancien_lecteur,
                            lecteur_actuel= lecteur_actuel,
                            historique= historique,
                            chemin_dict= chemin_dict_actuel,
                             ancien_chemin_dict= ancien_chemin_dict,
                              repertoire_actuel= repertoire_actuel
                              )
    continue


#todolist:

#Supprimer la key link dans _fconfig et rendre le chemin des fiches dynamique.
#Terminer le developpement de modif -n
#_fconfig est créée avant la validation complète. Tu prévois un nettoyage, mais cela complexifie les annulations.
#Ajouter le traceback aux except. Ameliorer les except
#Reaffecter lecteur_actuel et historique apres supression d'un dict
#Cohérence fichier json/disque
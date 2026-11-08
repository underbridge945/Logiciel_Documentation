from pathlib import Path
import os
from modules_dev.affichage_dev import affichage_fiches
from modules_dev.erreurs_dev import GAE

racine = Path(__file__).parent.parent.resolve()
os.chdir(racine)

def nwip(message):

    while True:

        user_input = input(message)

        if user_input.lower().strip() == "back":
            print("<-Back")
            return "///84ck*987_765_kj89kj76--9kj*"

        if user_input.lower().strip() == "exit":
            while True:

                user_input = input("Confirmer la fin de navigation:\nY = Oui\nN = Non\nInput = " ).strip().lower()
                if user_input not in ("y", "n", "o"):
                    GAE(erreur_a_afficher= "saisie_invalide")
                    continue
                elif user_input in ("o", "y"):
                    print("A la prochaine bg")
                    raise SystemExit(0)
                elif user_input == "n":
                    break
            continue

        return user_input
         

#Gestion de back/exit pour le tronc pincipal
def back_exit(input_,historique, lecteur,):   

    if input_ == 'back':
        if historique:
            nv_lecteur = historique.pop()

            return nv_lecteur

    if input_ == 'exit':
        while True:
            user_input = input("Confirmer la fin de navigation:\nY = Oui\nN = Non\nInput = " ).strip().lower()
            if user_input not in ("y", "n"):
                GAE(erreur_a_afficher= "saisie_invalide")
                continue
            elif user_input == "y":
                print("Ciao le sang")
                raise SystemExit(0)
            elif user_input == "n":
                return lecteur

#Consultation des fiches
def lecture_fiches(lecteur):

    if '_fconfig' in lecteur:
            while True:
                print("\ndes fiches sont disponibles, laquelle consulter ? ")
                affichage_fiche = lecteur['_fconfig']
    
                for x in affichage_fiche:
                    print('\n')
                    print(x)
                    print(f'Description : {affichage_fiche[x]['description']}')
    
                user_choice = nwip("\nEntrez le nom d'une fiche\nback/\n: ").strip().lower().replace(' ','_')
    
                if user_choice == "///84ck*987_765_kj89kj76--9kj*": break

                elif user_choice.lower() in affichage_fiche:
                    link = affichage_fiche[user_choice]['link']
                    affichage_fiches(link)
                    break
                else:
                    GAE(erreur_a_afficher= "dictnotfound")
                    

    elif not '_fconfig' in lecteur:
        GAE(erreur_a_afficher= "dictnotfound")

def navigation_inter_dict(user_selection,
                               ancien_lecteur,  
                                lecteur_actuel,
                                 historique,
                                  chemin_dict):
        
        if user_selection in lecteur_actuel and isinstance(lecteur_actuel[user_selection], dict):
            
            if user_selection == "_fconfig":
                print("Accès refusé")
                return lecteur_actuel, ancien_lecteur, chemin_dict
            #Le lecteur actuel est transféré dans ancien_lecteur avant le changement de lecteur.
            ancien_lecteur = lecteur_actuel
            #Le lecteur actuel est répertorié dans l'historique avant la changement de lecteur.
            historique.append(lecteur_actuel)
            #Définition du nouveau lecteur de navigation.
            lecteur_actuel = lecteur_actuel[user_selection]
            #Définition du nouveau chemin de dictionnaire après vérification d'un chemin.
            if  "_chemindict" in lecteur_actuel:
                chemin_dict = f'{lecteur_actuel['_chemindict']}'
            return lecteur_actuel, ancien_lecteur, chemin_dict

        else:
            return lecteur_actuel, ancien_lecteur, chemin_dict


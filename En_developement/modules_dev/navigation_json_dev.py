from pathlib import Path
from modules_dev.affichage_dev import affichage_fiches
from modules_dev.erreurs_dev import GAE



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
def back_exit(input_,historique, lecteur, chemin_dict):   

    if input_ == 'back':
        if historique:
            nv_lecteur, nv_chemin = historique.pop()

            return nv_lecteur, nv_chemin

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
                return lecteur, chemin_dict

#Consultation des fiches
def lecture_fiches(lecteur):

    if '_fconfig' in lecteur:
            while True:
                print("\ndes fiches sont disponibles, laquelle consulter ? ")
                lecteur_fconfig = lecteur['_fconfig']
    
                for x in lecteur_fconfig:
                    if isinstance(lecteur_fconfig[x], dict):
                        print('\n')
                        print(x)
                        print(f'Description : {lecteur_fconfig[x]['description']}')
    
                user_choice = nwip("\nEntrez le nom d'une fiche\nback/\n: ").strip().lower().replace(' ','_')
    
                if user_choice == "///84ck*987_765_kj89kj76--9kj*": break

                elif user_choice.lower() in lecteur_fconfig:
                    link = lecteur_fconfig[user_choice]['link']
                    affichage_fiches(link)
                    nwip("Entré pour continuer")
                    break
                else:
                    GAE(erreur_a_afficher= "dictnotfound")
                    

    elif not '_fconfig' in lecteur:
        GAE(erreur_a_afficher= "dictnotfound")

def navigation_inter_dict(user_selection,
                               ancien_lecteur,  
                                lecteur_actuel,
                                 historique,
                                  chemin_dict,
                                   ancien_chemin_dict,
                                    repertoire_actuel):
        
        if user_selection in lecteur_actuel and isinstance(lecteur_actuel[user_selection], dict):
            
            if user_selection == "_fconfig":
                print("Accès refusé")
                return lecteur_actuel, ancien_lecteur, chemin_dict, ancien_chemin_dict, repertoire_actuel
            
            ancien_lecteur = lecteur_actuel
            ancien_chemin_dict = chemin_dict
            historique.append((lecteur_actuel, chemin_dict))
            nouveau_lecteur = lecteur_actuel[user_selection]
            nouveau_repertoire = nouveau_lecteur["_repertoire"]
            chemin_dict = Path(ancien_chemin_dict / nouveau_repertoire)
            
            return (nouveau_lecteur,
                     ancien_lecteur,
                       chemin_dict,
                         ancien_chemin_dict,
                           nouveau_repertoire)

        else:
            GAE(erreur_a_afficher= "dictnotfound")
            return lecteur_actuel, ancien_lecteur, chemin_dict, ancien_chemin_dict, repertoire_actuel
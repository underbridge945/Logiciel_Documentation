from pathlib import Path
import os
from modules_dev.affichage_dev import affichage_fiches

racine = Path(__file__).parent.parent.resolve()
os.chdir(racine)

#Gestion de back/exit
def back_exit(input_,historique, lecteur,):   

    if input_ == 'back':
        if historique:
            nv_lecteur = historique.pop()

            return nv_lecteur

    if input_ == 'exit':
        while True:
            user_input = input("Confirmer la fin de navigation:\nY = Oui\nN = Non\nInput = " ).strip().lower()
            if user_input not in ("y", "n"):
                print("Erreur// réessayez\n")
                continue
            elif user_input == "y":
                print("FERMETURE")
                raise SystemExit(0)
            elif user_input == "n":
                return lecteur

#Consultation des fiches
def fiches(lecteur):

    if '_fconfig' in lecteur:
            while True:
                print("\ndes fiches sont disponibles, laquelle consulter ? ")
                affichage_fiche = lecteur['_fconfig']
    
                for x in affichage_fiche:
                    print('\n')
                    print(x)
                    print(f'Description : {affichage_fiche[x]['description']}')
    
                user_choice = input("\nEntrez le nom d'une fiche\nback/\n: ").strip().lower().replace(' ','_')
    
                if user_choice.lower() == "back":
                    break
                elif user_choice.lower() in affichage_fiche:
                    link = affichage_fiche[user_choice]['link']
                    affichage_fiches(link)
                    break
                else:
                    print("Erreur// Aucune correspondance.")
                    

    elif not '_fconfig' in lecteur:
        print("Erreur// Aucune fiche disponible.")


import os
from pathlib import Path
import json

RTR = Path(__file__).parent.resolve()
os.chdir(RTR)

historique = []
ancien_lecteur = ''

def filesnotfound():

    print("Erreur// Aucun correspondance")


def back_exit(input_,historique):   

    if input_ == 'back':
        if historique:
            back_ = historique.pop()
            return back_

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
                break


def affichage_json(fichier_chargee):

    for key, value in fichier_chargee.items():

        if isinstance(value, dict):
            if not key.startswith('_'):
                print(f'\n--> {key}')

        if not isinstance(value, dict):
            if not key.startswith('_'):
                print(f'\n{key.capitalize()} : {value}')


def verif_fiche_in_dict(lecteur):

    if '_fconfig' in lecteur:
        print('\nPrésence de fiche(s) détéctée(s), "f" pour les afficher.')


def fiches():

    if '_fconfig' in lecteur_actuel:
            while True:
                print("\ndes fiches sont disponibles, laquelle consulter ? ")
                affichage_fiches = lecteur_actuel['_fconfig']
    
                for x in affichage_fiches:
                    print('\n')
                    print(x)
                    print(f'Description : {affichage_fiches[x]['description']}')
    
                user_choice = input("\nEntrez le nom d'une fiche\nback/\n: ").strip().lower()
    
                if user_choice.lower() == "back":
                    break
                if user_choice.lower() in affichage_fiches:
                    link = affichage_fiches[user_choice]['link']
                    affichage_fiche(link)
                    break
                    

    if not '_fconfig' in lecteur_actuel:
        print("Erreur// Aucune fiche disponible.")

def creation_fiche(lecteur_racine, lecteur_actuel, ancien_lecteur):
    while True:
        if lecteur_actuel is ancien_lecteur.get('_fconfig'):
            lecteur_fconfig = lecteur_actuel
        elif '_fconfig' not in lecteur_actuel:
            lecteur_fconfig = lecteur_actuel['_fconfig'] = {}
        else: 
            lecteur_fconfig = lecteur_actuel['_fconfig']

        nouvelle_fiche_nom=input("Nommez la fiche : ").lower()
        if nouvelle_fiche_nom in lecteur_fconfig:
            print("ce nom de fiche existe déjà")
            continue
        nouvelle_fiche_description=input("Ajoutez une description : ").lower()
        nouvelle_fiche_filename=(f"{nouvelle_fiche_nom}.txt")
        nouvelle_fiche_link=(f"{RTR}/db/{nouvelle_fiche_filename}")

        with open(Path(nouvelle_fiche_link), 'x', encoding='utf-8')as f:
            pass

        lecteur_fconfig[nouvelle_fiche_nom] = {'description' : nouvelle_fiche_description, 'link' : nouvelle_fiche_link}
        with open(Path("d:/LogicielV2/json/exempleindex.json"), 'w', encoding='utf-8') as f:
            json.dump(lecteur_racine, f, ensure_ascii=False, indent=16)
        print('Création fiche réussis !')
        break


def affichage_fiche(chemin):
    chemin = Path(chemin.replace("\\","/"))
    if chemin.is_file():
        with open(chemin, 'r', encoding='utf-8') as f:
            affichage = f.read()
            print(affichage)
    else:
        filesnotfound()



with open("d:/LogicielV2/json/exempleindex.json", 'r', encoding='utf-8') as f:
    lecteurjson = json.load(f)
    lecteur_actuel = lecteurjson

while True:

    affichage_json(lecteur_actuel)
    verif_fiche_in_dict(lecteur_actuel)

    user_selection = input("\nEntrez:\n         ").strip().lower()

    if user_selection.lower() == 'f':
        fiches()
        continue

    if user_selection == 'ls':
            for cle, contenu in lecteur_actuel.items():
                print(f"\n-- {cle} ///")

                if isinstance(contenu, dict):
                    for sous_cle, valeur in contenu.items():
                        print(f"{sous_cle} / {type(valeur).__name__}")
                else:
                    print(contenu)

            continue
    
    if user_selection == 'nf':
        creation_fiche(lecteurjson,lecteur_actuel,ancien_lecteur)
        continue

    if user_selection in ('exit', 'back'):
        if user_selection == 'back' and not historique:
            print("Erreur// Retour en arrière impossible.")
            continue
        else:
            lecteur_actuel = back_exit(user_selection, historique)    
            continue

    elif user_selection in lecteur_actuel and isinstance(lecteur_actuel[user_selection], dict):
            ancien_lecteur = lecteur_actuel
            historique.append(lecteur_actuel)
            lecteur_actuel = lecteur_actuel[user_selection]
                
            continue
    else:
            filesnotfound()


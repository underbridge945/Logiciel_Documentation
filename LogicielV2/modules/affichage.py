from pathlib import Path
from modules.erreurs import dictnotfound
import os

def affichage_json(lecteur, chemindict):

    print(f'--------------------------------------------------------------------------------------------------\n{chemindict}\n-')

    for key, value in lecteur.items():

        if isinstance(value, dict):
            if not key.startswith('_'):
                print(f'\n--> {key}')

        if not isinstance(value, dict):
            if not key.startswith('_'):
                print(f'\n{key.capitalize()} : {value}')


def verif_fiche_in_dict(lecteur):

    if '_fconfig' in lecteur:
        print('\nPrésence de fiche(s) détéctée(s), "f" pour les afficher.')
        

def affichage_fiches(chemin):
    chemin = Path(chemin.replace("\\","/"))
    if chemin.is_file():
        with open(chemin, 'r', encoding='utf-8') as f:
            affichage = f.read()
            print(affichage)
    else:
        dictnotfound()

racine = Path(__file__).parent.parent.resolve()
os.chdir(racine)
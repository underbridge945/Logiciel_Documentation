from pathlib import Path
from modules.erreurs import dictnotfound
import os

racine = Path(__file__).parent.parent.resolve()
os.chdir(racine)

#Affichage de lecteur
def affichage_json(lecteur, chemindict):

    #Définition du format d'affichage
    print(f'--------------------------------------------------------------------------------------------------\n{chemindict}\n-')

    for key, value in sorted(lecteur.items(), key=lambda x: (isinstance(x, dict), x[0].lower())):

        if isinstance(value, dict):
            if not key.startswith('_'):
                print(f'\n--> [{key}]')

        if not isinstance(value, dict):
            if not key.startswith('_'):
                print(f'\n{key.capitalize()} : {value}')

#Vérification de la présence de fiches dans le lecteur actuel
def verif_fiche_in_dict(lecteur):

    if '_fconfig' in lecteur:
        print('\nPrésence de fiche(s) détéctée(s), "f" pour les afficher.')
        
#Affichage des fiches
def affichage_fiches(chemin):

    #Conversion du chemin du fichier str --> Path
    chemin = Path(chemin.replace("\\","/"))

    #Vérification de l'éxistance du fichier
    if chemin.is_file():

        #Ouverture du fichier en mode lecture
        with open(chemin, 'r', encoding='utf-8') as f:

            #Création d'une variable contenant le fichier à lire
            affichage = f.read()

            print(affichage)

    #Erreur si le fichier n'existe pas
    else:
        dictnotfound()

#--------------------


def affichage_ls()



















from pathlib import Path
from modules_dev.erreurs_dev import GAE
import traceback



def affichage_cmd(cmd):

    print("\n"
        "Commandes du Programmes:\n")
    for x, z in cmd.items():
        print(f"{x} : {z}")
    print("\n")

#Affichage de lecteur
def affichage_json(lecteur,
                    chemindict):

    #Définition du format d'affichage
    print(f'--------------------------------------------------------------------------------------------------\n{chemindict}\n-')

    for key, value in sorted(
        lecteur.items(),
          key=lambda x:
            (isinstance(x, dict),
              x[0].lower())):

        if isinstance(value, dict):
            if not key.startswith('_'):
                print(f'--> [{key}]\n')

        if not isinstance(value, dict):
            if not key.startswith('_'):
                print(f'{key.capitalize()} : {value}\n')

#Vérification de la présence de fiches dans le lecteur actuel
def verif_fiche_in_dict(lecteur):

    if '_fconfig' in lecteur:
        print('Présence de fiche(s) détéctée(s), "f" pour les afficher.\n')
        
#Affichage des fiches
def affichage_fiches(chemin):

    #Conversion du chemin du fichier str --> Path
    chemin = Path(chemin.replace("\\","/"))

    #Vérification de l'éxistance du fichier
    if chemin.is_file():

        #Ouverture du fichier en mode lecture
        
        with open(chemin, 'r', encoding='utf-8') as f:

            #Création d'une variable contenant le fichier à lire
            try:

                affichage = f.read()

             except Exception:
                return


            print(f"\n-------------\n{affichage}\n"
                  "-------------\n")

    #Erreur si le fichier n'existe pas
    else:
        GAE(erreur_a_afficher= "dictnotfound\n")

#--------------------


def affichage_ls(lecteur):

    print("\n")

    for cle, contenu in sorted(
        lecteur.items(),
          key=lambda x:
            (isinstance(x[1],
             dict),
               x[0].lower())
               ):
        
        if isinstance(contenu, dict):
            print(f"\n----> [{cle}]:")
        if isinstance(contenu, str):
            print(f"{cle} : {contenu}")

        if isinstance(contenu, dict):
            for sous_cle, valeur in sorted(
                contenu.items(),
                  key=lambda x:
                    (isinstance(x[1], dict),
                      x[0].lower())
                    ):
                
                if isinstance(valeur, dict):
                    print(f"--> [{sous_cle}]")
                            
                if isinstance(valeur, str):
                    print(f'{sous_cle} : {valeur}')
                             

    input('\n \nEntrée pour continuer')


















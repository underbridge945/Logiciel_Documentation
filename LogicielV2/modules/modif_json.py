from pathlib import Path
import json

#Sauvegarder une modification de l'arborescence du dictionnaire Json
def sauvegarder_json(lecteur_racine, chemin):

    #Conversion du chemin str --> Path
    chemin = Path(chemin)

    #Conversion avant de toucher au fichier original
    try:
        contenu = json.dumps(
            lecteur_racine,
            ensure_ascii=False,
            indent=16
    )

        #Création d'un fichier temporaire à partir du chemin prédéfinis dans la fonction d'appel
        fichier_temporaire = chemin.with_suffix(".tmp")

        #Sauvegarde du nouveau lecteur dans un fichier temporaire
        fichier_temporaire.write_text(contenu, encoding="utf-8")

        #Si le fichier temporaire s'est correctement sauvegardé il remplace le fichier Json actuel
        fichier_temporaire.replace(chemin)

    #Gestion des erreurs potentielles    
    except Exception as erreur:
         print(type(erreur).__name__)
         raise
         

#Ajouter une imbrication au dictionnaire
def creation_dict(lecteur, ancien_lecteur, lecteurracine, chemin_actuel, rtr, contenu_res, car_intrd):

    if ancien_lecteur is not None and lecteur is ancien_lecteur.get('_fconfig'):
                print("Erreur// impossible de modifier l'espace _fconfig")
                return
   
    while True:
            verif = None
            old_str = None
            nv_dict_nom = input('Key : ').strip().lower()
            nv_dict_nom = '_'.join(nv_dict_nom.split())

            if nv_dict_nom in contenu_res:
                print("Erreur// Impossible d'utiliser ce nom.")
                continue
            if any(contenu in nv_dict_nom for contenu in car_intrd):
                 print(f"Erreur// Le nom ne doit pas contenir de caractères interdits  {car_intrd} ")
                 continue
            if nv_dict_nom == "":
                 print("Le nom ne doit pas être vide")
                 continue
            if nv_dict_nom == 'back':
                print('annulé')
                return
            if nv_dict_nom in lecteur and isinstance(lecteur[nv_dict_nom], dict):
                print('Erreur// Ce nom est déjà utilisé par un dict existant dans ce lecteur')
                continue

            if nv_dict_nom in lecteur and isinstance(lecteur[nv_dict_nom], str):
                while True:
                    
                        verif = input('Attention, cette nom pointe déjà un contenu str, poursuivre ?\nNon = N\nOui = Y/O ').strip().lower()
                        if verif in ('y', 'o'):
                            old_str = lecteur.get(nv_dict_nom)
                            break

                        if verif == 'n':
                            print('Entrez une nouvelle key valide')
                            break
                            
                        if verif == 'back':
                            print('annulé')
                            return
                        else:
                            print('Erreur// Saisie invalide.')
                            continue
            if verif == 'n':
                 continue
            else:
                break
            
    nvrepertoire = nv_dict_nom
    nvchemin = chemin_actuel + nv_dict_nom +('/')
    lecteur[nv_dict_nom] = {'_repertoire' : nvrepertoire, '_chemindict' : (nvchemin)}

    try:
        sauvegarder_json(lecteurracine, rtr / 'json' / 'exempleindex.json')

    except Exception as erreur:
        lecteur.pop(nv_dict_nom, None)
        if old_str is not None:
            lecteur[nv_dict_nom] = old_str
        print('Echec de la création du dict.')
        return


    print('Modification réussie.')


#Creation d'une fiche + création de son dictionnaire contenant ses données de config si il n'en existe pas dans le lecteur actuel
#lecteur_fconfig = lecteur.setdefault('_config, {})
#lorsque l'accés à uconfig sera restreint
def creation_fiche(lecteur_racine, lecteur, ancien_lecteur,rtr, chemin_dict, car_intrd ):
    while True:
        if ancien_lecteur is not None and lecteur is ancien_lecteur.get('_fconfig'):
                lecteur_fconfig = lecteur
        elif '_fconfig' not in lecteur:
                lecteur_fconfig = lecteur['_fconfig'] = {}
        else: 
                lecteur_fconfig = lecteur['_fconfig']


        nouvelle_fiche_nom=input("Nommez la fiche : ").lower().strip()
        nouvelle_fiche_nom = '_'.join(nouvelle_fiche_nom.split())

        if nouvelle_fiche_nom == 'back':
            if not lecteur_fconfig:
                if ancien_lecteur is not None and lecteur is ancien_lecteur.get('_fconfig'):
                    ancien_lecteur.pop('_fconfig', None)
                else:
                    lecteur.pop('_fconfig', None)

            print('annulé')
            break

        if nouvelle_fiche_nom == '':
             print("Erreur// Le nom ne peut pas être vide.")
             continue
        
        if any(contenu in nouvelle_fiche_nom for contenu in car_intrd):
             print(f'Erreur// Le nom ne doit pas contenir de caractères interdits {car_intrd} ')
             continue
        
        if nouvelle_fiche_nom in lecteur_fconfig:
            print("Erreur// ce nom de fiche existe déjà")
            continue

        nouvelle_fiche_description=input("Ajoutez une description : ").lower().strip()

        if nouvelle_fiche_description == 'back':
            if not lecteur_fconfig:
                if ancien_lecteur is not None and lecteur is ancien_lecteur.get('_fconfig'):
                    ancien_lecteur.pop('_fconfig', None)
                else:
                    lecteur.pop('_fconfig', None)

            print('annulé')
            break

        nouvelle_fiche_filename=(f"{nouvelle_fiche_nom}.txt")
        nouvelle_fiche_link=(f"{rtr}/{chemin_dict}/{nouvelle_fiche_filename}")

        chemin_fiche = Path(nouvelle_fiche_link)

        try:
            chemin_fiche.parent.mkdir(parents=True, exist_ok=True)
            
            chemin_fiche.touch(exist_ok=False)

        except FileExistsError:
            print("Ce nom de fichier est déjà pris.")
            if not lecteur_fconfig:
                if ancien_lecteur is not None and lecteur is ancien_lecteur.get('_fconfig'):
                    ancien_lecteur.pop('_fconfig', None)
                else:
                    lecteur.pop('_fconfig', None)
            continue
                 
        except Exception as erreur1:
            if not lecteur_fconfig:
                if ancien_lecteur is not None and lecteur is ancien_lecteur.get('_fconfig'):
                    ancien_lecteur.pop('_fconfig', None)
                else:
                    lecteur.pop('_fconfig', None)
            print (type(erreur1).__name__)
            print('Echec de creation de la fiche')
            continue
        

        
        try:
            lecteur_fconfig[nouvelle_fiche_nom] = {
                'description': nouvelle_fiche_description,
                'link': nouvelle_fiche_link
            }

            sauvegarder_json(
                lecteur_racine,
                rtr / "json" / "exempleindex.json"
            )

        except Exception as erreur:
            lecteur_fconfig.pop(nouvelle_fiche_nom, None)

            if not lecteur_fconfig:
                if ancien_lecteur is not None and lecteur is ancien_lecteur.get('_fconfig'):
                    ancien_lecteur.pop('_fconfig', None)
                else:
                    lecteur.pop('_fconfig', None)

            chemin_fiche.unlink(missing_ok=True)

            print(type(erreur).__name__)
            print("Échec de la création fiche")
            continue

        print("Modification réussie.")
        
        
        
        
        
#--------------------
        
        
        
#Supression d'une fiche
def suppression_creation_fiche():
    def modif_fiche():
        #Demander la modification â faire
            #modifier le nom de la fiche
                #modifier le chemin de la fiche sur le disque et dans le dict(_link)
            #modifier le contenu de la fiche
        
    
    def supression_fiche():
        #Affichage des fiches présente dans ce dict
        #Selection de la fiche à supprimer
        #Confirmation du choix
        #Suppression de la fiche dans le dict
        #Suppression de la fiche sur le disque
        #Supression du dossier actuelle si vide de fichiers/dossiers
            #Supression des dossiers parents jusqu'à revenir dans un dossier parent contenant un fichier
        

#Suppression d'un dictionnaire
def suppression_modif_dict(lecteur_actuel,reserve,):
    
    if ancien_lecteur and lecteur_actuel is ancien_lecteur["_fconfig"]
        print("Erreur// La modification de ce lecteur n'est pas autorisé.")
        return
    
    choix = input("Suppression - supp\n Modification - modif").lower()
    
    if choix == "modif":
        modif_dict(lecteur_actuel)
        
    if choix == "supp"
        suppression_dict(lecteur_actuel):
        
    def modif_dict(lecteur_actuel, reserve):
        
        sauvegarde_lecteur_actuel = lecteur_actuel
        
                    
        #Demander la modification à faire
        choix = input("Ajouter une key/value - add\n"
                    "Supprimer une key/value - supp\n"
                    "Modifier une key/value - modif\n"
                    "Modifier le nom du dict - modif -n\n"
                    ":"
                    ).lower().strip()
                    
            #Ajouter une Key/Value
            if choix == "add":
            
                while True:
                
                    new_key = input("Entrez une nomination
                             (Exemple : "Decription :\n").lower().strip()
                            new_key = '_'.join(new_key.split)
                    if isinstance(lecteur_actuel[new_key], str) in lecteur_actuel:
                        verif_new_key_exist = input("Cette nomination existe déjà, voulez vous la remplacer ?\n"
                                "Oui = y/o\n"
                                "Non = n\n"
                                :).lower().strip()
                            
                        if verif_new_key_exist in ("y", "o"):
                            pass
                        if verif_new_key_exist == "n":
                            continue
                                
                    new_value = input("Entrez le texte correspondant :\n)
                    
                    lecteur_actuel[new_key] = new_value
                    print("Succés)
                    break
            #Supprimer une Key/Value
            if choix == "supp":
                
                while True:
                    content_to_delete = input("Entrez la nomination du contenu à supprimer").lower().strip()
                    
                    if content_to_delete in reserve:
                        print("Supression non-autorisé")
                        continue
                        
                    elif content_to_delete in lecteur_actuel:
                        
                        if isinstance(lecteur_actuel[content_to_delete, str):
                        verif_delete_content = input("Confirmez la supression de cette key/value\n"
                                "Oui = y/o\n"
                                "Non = n\n"
                                :).lower().strip()
                                
                            if verif_delete_content == "n"
                                print("annulé")
                                continue
                            if verif_delete_content in ("y", "o")
                                lecteur_actuel.pop(content_to_delete)
                                
                        if isinstance(lecteur_actuel[content_to_delete], dict
                            verif_delete_content = input("Confirmez la supression de cette key/value\n"
                                "//Avertissement//\n"
                                "La suppression de cette nomination entrainera la suppression de toute l'imbrication qui en dépend\n"
                                "Confirmez votre choix\n"
                                "Oui = y/o\n"
                                "Non = n\n"
                                :").lower().strip()
                                
                            if verif_delete
                        
                    else:
                    
                    
            #Modifier une Key/Value existante
                #Entrer la key/value à modifier
                #Définir le contenu impossible à modifier
                #Modifier la key
                #Modifier la Value
            #Modifier le nom du dict
                #Modifier le chemin_dict qui pointe vers le dictionnaire peut importe le niveau d'imbrication
                #Modifier la key/value _chemindict des fiches déjà crées dans ce dict et ses imbrications
                #Modifier le nom des dossier sur disque pour correspondre avec son chemin équivalent dict
    
    def suppression_dict():
        #Definir le cadre d'autorisation de suppression d'un divt
        
            #Demander la confirmation de l'utilisateur
            
            #Supression du dict et de ses références

















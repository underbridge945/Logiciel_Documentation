from pathlib import Path
import json
import shutil
from modules_dev.affichage_dev import affichage_json

#Sauvegarder une modification de l'arborescence du dictionnaire Json
def sauvegarder_json(lecteur_racine, chemin_json):

    #Conversion du chemin str --> Path
    chemin_json = Path(chemin_json)

    #Conversion avant de toucher au fichier original
    try:
        contenu = json.dumps(
            lecteur_racine,
            ensure_ascii=False,
            indent=16
    )

        #Création d'un fichier temporaire à partir du chemin prédéfinis dans la fonction d'appel
        fichier_temporaire = chemin_json.with_suffix(".tmp")

        #Sauvegarde du nouveau lecteur dans un fichier temporaire
        fichier_temporaire.write_text(contenu, encoding="utf-8")

        #Si le fichier temporaire s'est correctement sauvegardé il remplace le fichier Json actuel
        fichier_temporaire.replace(chemin_json)

    #Gestion des erreurs potentielles    
    except Exception as erreur:
         print(type(erreur).__name__)
         raise
         

#Ajouter une imbrication au dictionnaire
def creation_dict(lecteur, ancien_lecteur, lecteurracine, chemin_actuel, chemin_json, contenu_res, car_intrd):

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
        sauvegarder_json(lecteurracine, chemin_json)

    except Exception as erreur:
        lecteur.pop(nv_dict_nom, None)
        if old_str is not None:
            lecteur[nv_dict_nom] = old_str
        print(f'Echec de la création du dict.{erreur}')
        return

    chemin_disque_new_dict = Path(nvchemin)

    try:

        chemin_disque_new_dict.mkdir(parents = True, exist_ok = True)

    except Exception as erreur:
         print(f"Erreur lors de la création du fichier sur le disque.{erreur}")
         return



    print('Modification réussie.')


#Creation d'une fiche + création de son dictionnaire contenant ses données de config si il n'en existe pas dans le lecteur actuel
#lecteur_fconfig = lecteur.setdefault('_config, {})
#lorsque l'accés à uconfig sera restreint
def creation_fiche(lecteur_racine, lecteur, ancien_lecteur,rtr, chemin_dict, car_intrd, chemin_json ):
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
                chemin_json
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
        break


def modif_dict(rtr, chemin_json , lecteur_actuel, lecteur_racine, repertoire_reserve, car_int, chemin_dict):
        
    sauvegarde_lecteur_actuel = lecteur_actuel
        
    while True:

        #Demander la modification à faire
        choix = input("Ajouter une key/value (str) - add\n"
                    "Supprimer une key/value (str) - supp\n"
                    "Modifier une key/value (str) - modif\n"
                    "Modifier le nom du dict - modif -n"
                    ": "
                    ).lower().strip()

        if choix == "back":
            return
                    
            #Ajouter une Key/Value
        elif choix == "add":

            while True:

                verif_new_key_exist = None

                new_key = input("Entrez une nomination / "
                            "Exemple : 'Decription' : "
                            ).lower().strip()
                new_key = '_'.join(new_key.split())

                if any(caractere in new_key for caractere in car_int):
                     print("Présence de caractères interdits\n")
                     continue

                if new_key == "back":
                    print('annulé\n')
                    break

                if not new_key:
                     print("La nomination ne peut pas être vide.\n")
                     continue

                if new_key in repertoire_reserve:
                     print("Impossible d'utiliser cette nomination.\n")
                     continue


                if new_key in lecteur_actuel and isinstance(lecteur_actuel[new_key], str):

                    while verif_new_key_exist not in ("y", "n", "o"):
                        verif_new_key_exist = input("Cette nomination existe déjà, voulez vous la remplacer ?\n"
                            "Oui = y/o\n"
                            "Non = n\n"
                            ": ").lower().strip()
                        
                        if verif_new_key_exist not in ('y', 'n', 'o'):
                            print("Merci d'entrer une saisie valide.\n")

                if verif_new_key_exist == "n":
                     continue
                                     
                if new_key in lecteur_actuel and isinstance(lecteur_actuel[new_key], dict):
                        print("cette nomination existe déjà et pointe vers un dictionnaire, impossible de la remplacer.\n")
                        continue
                            
                new_value = input("Entrez le texte correspondant : ")
                if new_value == 'back':
                     print("annulé\n")
                     break
                
                lecteur_actuel[new_key] = new_value

                try:
                    sauvegarder_json(lecteur_racine, chemin_json)
                except Exception:
                    continue

                print("Succés\n")
                break

            #Supprimer une Key/Value
        elif choix == "supp":
                
            while True:

                    affichage_json(lecteur_actuel, chemin_dict)
                    
                    content_to_delete = input("\nEntrez la nomination du contenu à supprimer : ").lower().strip()

                    if content_to_delete == "back":
                        print("annulé\n")
                        break
                        
                    elif content_to_delete in lecteur_actuel:

                        while True:

                            if content_to_delete in repertoire_reserve :
                                print("Supression non-autorisée\n")
                                break

                            if isinstance(lecteur_actuel[content_to_delete], str):
                                verif_delete_content = input("Confirmez la supression de cette key/value\n"
                                    "Oui = y/o\n"
                                    "Non = n\n"
                                    ": ").lower().strip()
                                    
                                if verif_delete_content == "n":
                                    print("annulé\n")
                                    break

                                if verif_delete_content in ("y", "o"):
                                    lecteur_actuel.pop(content_to_delete)

                                    try:
                                        sauvegarder_json(lecteur_racine, chemin_json)
                                    except Exception:
                                        continue

                                    print("Succés\n")
                                    break

                                else:
                                    print("Saisie inccorecte.\n")
                                    continue
                                    
                            if isinstance(lecteur_actuel[content_to_delete], dict):
                                verif_delete_content = input("Confirmez la supression de cette key/value\n"
                                    "//Avertissement//\n"
                                    "La suppression de cette nomination entrainera la suppression de toute l'imbrication qui en dépend\n"
                                    "Confirmez votre choix\n"
                                    "Oui = y/o\n"
                                    "Non = n\n"
                                    ": "                               ).lower().strip()

                                if verif_delete_content == "n":
                                    print("annulé\n")
                                    break

                                if verif_delete_content in ("y", "o"):

                                    chemin_file__to_delete = Path(lecteur_actuel[content_to_delete]["_chemindict"]).resolve()
                                    chemin_parent = Path(lecteur_actuel['_chemindict']).resolve()
                                    chemin_cible = (chemin_parent / content_to_delete).resolve()
                                    racine_autorise = Path(Path(rtr)/"S").resolve()

                                    if (
                                    content_to_delete == chemin_file__to_delete.name
                                    and chemin_cible.parent == chemin_parent
                                    and chemin_parent.is_relative_to(racine_autorise)
                                    and chemin_parent.is_dir()
                                    and chemin_file__to_delete == chemin_cible
                                    and chemin_file__to_delete.is_dir()
                                    and chemin_file__to_delete.is_relative_to(racine_autorise)
                                    and chemin_file__to_delete != racine_autorise
                                    ):
                                        
                                        try:
                                            shutil.rmtree(chemin_file__to_delete)

                                        except Exception as erreur:
                                            print(f"La suppression a échouée. {erreur}\n")
                                            break

                                        lecteur_actuel.pop(content_to_delete)

                                        try:
                                            sauvegarder_json(lecteur_racine, chemin_json)
                                        except Exception:
                                            break

                                        print("Succés\n")
                                        break

                                    else:
                                        print("Un problème est survenue.\n")
                                        break

                                else:
                                    print("Saisie incorrecte.\n")
                                    continue
                                 
                    else:
                         print("Aucune correspondance.\n")
                         continue
        
        else:
            print("Saisie Invalide.\n")
            continue

        
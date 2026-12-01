from pathlib import Path
import json
import shutil
from modules_dev.affichage_dev import affichage_json
from modules_dev.erreurs_dev import GAE
from modules_dev.navigation_json_dev import nwip
from copy import deepcopy


def sauvegarde_lecteur(lecteur_actuel):

    sauvegarde = deepcopy(lecteur_actuel)
    return sauvegarde

def rollback_sauvegarde_lecteur(sauvegarde,
                                 lecteur_actuel):
    
    lecteur_actuel.clear()
    lecteur_actuel.update(sauvegarde)

#Sauvegarder une modification de l'arborescence du dictionnaire Json
def sauvegarder_json(sauvegarde,
                      lecteur_actuel,
                        lecteur_racine,
                          chemin_json):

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
         rollback_sauvegarde_lecteur(sauvegarde, lecteur_actuel)
         GAE(erreur_a_afficher= "echec_sauvegarde_json",
              if_as_erreur= erreur)
         raise
         

#Ajouter une imbrication au dictionnaire
def creation_dict(lecteur,
                   ancien_lecteur,
                     lecteurracine,
                       chemin_actuel,
                         chemin_json,
                           contenu_res,
                             car_intrd):

    if ancien_lecteur is not None and lecteur is ancien_lecteur.get('_fconfig'):     
        GAE(erreur_a_afficher= "modif_secure_repertory" )
        return
    
    save = sauvegarde_lecteur(lecteur)

    while True:
            
            verif = None

            nv_dict_nom = nwip('Nomination : ').strip().lower()
            if nv_dict_nom == "///84ck*987_765_kj89kj76--9kj*": return

            nv_dict_nom = '_'.join(nv_dict_nom.split())

            
            if nv_dict_nom in contenu_res:
                GAE(erreur_a_afficher= "nom_reserve", if_contenu_res= contenu_res)
                continue

            if any(contenu in nv_dict_nom for contenu in car_intrd):
                 GAE(erreur_a_afficher= "car_int", 
                     if_car_int= car_intrd)
                 continue
            
            if nv_dict_nom == "":
                 GAE(erreur_a_afficher= "nom_vide")
                 continue
            
            if nv_dict_nom in lecteur and isinstance(lecteur[nv_dict_nom], dict):
                GAE(erreur_a_afficher= "nom_is_dict")
                continue

            if nv_dict_nom in lecteur and isinstance(lecteur[nv_dict_nom], str):
                while True:
                    
                        verif = nwip('Attention, cette nom pointe déjà un contenu str, poursuivre ?\nNon = N\nOui = Y/O\n: ').strip().lower()
                        if verif in ('y', 'o'):
                            break

                        if verif == 'n':
                            break
                            
                        if verif is None: return

                        else:
                            GAE(erreur_a_afficher= "saisie_invalide")
                            continue

            if verif == 'n':
                 continue
            else:
                break

    chemin_disque_new_dict = Path(chemin_actuel / nv_dict_nom)

    try:

        chemin_disque_new_dict.mkdir(parents = True, exist_ok = True)

    except Exception as erreur:
         GAE(erreur_a_afficher= "echec_sauvegarde_disque", if_as_erreur= erreur)
         return

    try:
        
        lecteur[nv_dict_nom] = {'_repertoire' : nv_dict_nom}

        sauvegarder_json(save,
                          lecteur,
                            lecteurracine,
                              chemin_json
                              )

    except Exception as erreur:

        try: 
            chemin_disque_new_dict.unlink()
        
        except Exception as erreur:
            GAE(erreur_a_afficher= "echec_sauvegarde_disque", if_as_erreur= erreur)
        return



    print('Modification réussie.')


#Creation d'une fiche + création de son dictionnaire contenant ses données de config si il n'en existe pas dans le lecteur actuel
#lecteur_fconfig = lecteur.setdefault('_config, {})
#lorsque l'accés à uconfig sera restreint
def creation_fiche(lecteur_racine,
                    lecteur,
                      ancien_lecteur, 
                      rtr,
                        chemin_dict,
                          car_int,
                            chemin_json,
                              contenu_res
                              ):
    
    save = sauvegarde_lecteur(lecteur)
  
    while True:

        if '_fconfig' not in lecteur:
            lecteur_fconfig = lecteur['_fconfig'] = {}

        else: 
            lecteur_fconfig = lecteur['_fconfig']


        nouvelle_fiche_nom = nwip("Nommez la fiche : ").lower().strip()
        nouvelle_fiche_nom = '_'.join(nouvelle_fiche_nom.split())

        if nouvelle_fiche_nom == "///84ck*987_765_kj89kj76--9kj*":

            if not lecteur_fconfig:
                lecteur.pop('_fconfig', None)

            break

        if nouvelle_fiche_nom == '':
             GAE(erreur_a_afficher= "nom_vide")
             continue

        if nouvelle_fiche_nom in contenu_res:
            GAE(erreur_a_afficher= "nom_reserve", if_contenu_res= contenu_res)
            continue
        
        if any(contenu in nouvelle_fiche_nom for contenu in car_int):
             GAE(erreur_a_afficher= "car_int", if_car_int= car_int)
             continue
        
        if nouvelle_fiche_nom in lecteur_fconfig:
            GAE(erreur_a_afficher= "fiche_existante")
            continue

        nouvelle_fiche_description = nwip("Ajoutez une description : ").lower().strip()

        if nouvelle_fiche_description == "///84ck*987_765_kj89kj76--9kj*":

            if not lecteur_fconfig:
                lecteur.pop('_fconfig', None)

            break

        nouvelle_fiche_filename=(f"{nouvelle_fiche_nom}.txt")
        nouvelle_fiche_link= chemin_dict / nouvelle_fiche_filename


        try:
            
            nouvelle_fiche_link.parent.mkdir(parents=True, exist_ok=True)
            nouvelle_fiche_link.touch(exist_ok=False)

        except FileExistsError:
            GAE(erreur_a_afficher= "fichier_existant_disque")

            if not lecteur_fconfig:

                if ancien_lecteur is not None and lecteur is ancien_lecteur.get('_fconfig'):
                    ancien_lecteur.pop('_fconfig', None)

                else:
                    lecteur.pop('_fconfig', None)

            continue
                 
        except Exception as erreur:

            if not lecteur_fconfig:

                if ancien_lecteur is not None and lecteur is ancien_lecteur.get('_fconfig'):
                    ancien_lecteur.pop('_fconfig', None)

                else:
                    lecteur.pop('_fconfig', None)

            GAE(erreur_a_afficher= "echec_sauvegarde_disque", if_as_erreur= erreur)
            print('Echec de creation de la fiche')
            continue
        
        try:

            lecteur_fconfig[nouvelle_fiche_nom] = {
                'description': nouvelle_fiche_description
            }

            sauvegarder_json(
                save,
                lecteur,
                lecteur_racine,
                chemin_json
                )

        except Exception as erreur:
            nouvelle_fiche_link.unlink(missing_ok=True)
            print(f"Échec de la création fiche\n")
            continue

        print("Modification réussie.")
        break



 
                    


def add_key_value(lecteur_actuel,
                   car_int,
                    repertoire_reserve,
                     lecteur_racine,
                      chemin_json
                     ):

            save = sauvegarde_lecteur(lecteur_actuel)

            while True:

                verif_new_key_exist = None

                new_key = nwip("Entrez une nomination : "
                            ).lower().strip()
                if new_key == "///84ck*987_765_kj89kj76--9kj*": return
                new_key = '_'.join(new_key.split())

                if any(caractere in new_key for caractere in car_int):
                     GAE(erreur_a_afficher= "car_int", if_car_int= car_int)
                     continue

                if not new_key:
                     GAE(erreur_a_afficher= "nom_vide")
                     continue

                if new_key in repertoire_reserve:
                     GAE(erreur_a_afficher= "repertoire_res", if_repertoire_res= repertoire_reserve)
                     continue


                if new_key in lecteur_actuel and isinstance(lecteur_actuel[new_key], str):

                    while verif_new_key_exist not in ("y", "n", "o"):
                        verif_new_key_exist = nwip("Cette nomination existe déjà, voulez vous la remplacer ?\n"
                            "Oui = y/o\n"
                            "Non = n\n"
                            ": ").lower().strip()
                        
                        if verif_new_key_exist not in ('y', 'n', 'o'):
                            GAE(erreur_a_afficher= "saisie_invalide")

                if verif_new_key_exist == "n":
                     continue
                                     
                if new_key in lecteur_actuel and isinstance(lecteur_actuel[new_key], dict):
                        GAE(erreur_a_afficher= "nom_is_dict")
                        continue
                            
                new_value = nwip("Entrez le texte correspondant : ")
                if new_value == "///84ck*987_765_kj89kj76--9kj*": return

                try:

                    lecteur_actuel[new_key] = new_value

                    sauvegarder_json(save, lecteur_actuel, lecteur_racine, chemin_json)

                except Exception:
                    return

                print("Succés\n")
                return

def supp_key_value_dict(lecteur_actuel,
                    chemin_dict,
                     repertoire_reserve,
                     lecteur_racine,
                      chemin_json,
                       ):
     
            while True:

                    save = sauvegarde_lecteur(lecteur_actuel)

                    print(f'{lecteur_actuel["_repertoire"]}:')
                    affichage_json(lecteur_actuel, chemin_dict)
                    
                    content_to_delete = nwip("\nEntrez la nomination du contenu à supprimer : ").lower().strip()
                    content_to_delete = '_'.join(content_to_delete.split())

                    if content_to_delete == "///84ck*987_765_kj89kj76--9kj*": return
                        
                    elif content_to_delete in lecteur_actuel:

                        while True:

                            if content_to_delete in repertoire_reserve :
                                GAE(erreur_a_afficher= "modif_secure_repertory")
                                break

                            if isinstance(lecteur_actuel[content_to_delete], str):
                                verif_delete_content = nwip("Confirmez la supression de cette key/value\n"
                                    "Oui = y/o\n"
                                    "Non = n\n"
                                    ": ").lower().strip()
                                    
                                if verif_delete_content == "n":
                                    break

                                if verif_delete_content in ("y", "o"):

                                    try:
                                        lecteur_actuel.pop(content_to_delete)
                                        sauvegarder_json(save, lecteur_actuel, lecteur_racine, chemin_json)
                                    
                                    except Exception:
                                        break

                                    print("Succés\n")
                                    break

                                else:
                                    GAE(erreur_a_afficher= "saisie_invalide")
                                    continue
                                    
                            if isinstance(lecteur_actuel[content_to_delete], dict):
                                verif_delete_content = nwip("Confirmez la supression de cette key/value\n"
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

                                    chemin_file__to_delete = ( chemin_dict / content_to_delete ).resolve()
                                    chemin_parent = chemin_dict.resolve()
                                    chemin_cible = (chemin_parent / content_to_delete).resolve()
                                    racine_autorise = Path("S").resolve()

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
                                            lecteur_actuel.pop(content_to_delete)
                                            sauvegarder_json(save, lecteur_actuel, lecteur_racine, chemin_json)

                                        except Exception:
                                            break

                                        try:
                                            shutil.rmtree(chemin_file__to_delete)

                                        except Exception as erreur:
                                            GAE(erreur_a_afficher= "echec_sauvegarde_disque", if_as_erreur= erreur)
                                            print(f"La suppression a échouée.")
                                            break


                                        print("Succés\n")
                                        break

                                    else:
                                        print("Un problème est survenue.\n")
                                        break

                                else:
                                    GAE(erreur_a_afficher= "saisie_invalide")
                                    continue
                                 
                    else:
                         GAE(erreur_a_afficher= "dictnotfound")
                         continue

def modif_dict(chemin_json,
                  lecteur_actuel,
                    lecteur_racine,
                      repertoire_reserve,
                        car_int,
                          chemin_dict,
                          ):


    verif_new_key_exist = None
    
    while True:

        save = sauvegarde_lecteur(lecteur_actuel)

        verif_new_key_exist = None

        print(f'{lecteur_actuel["_repertoire"]}:')
        affichage_json(lecteur_actuel, chemin_dict)

        content_to_modif = nwip("Entrez la nomination du contenu à modifier : ").lower().strip()
        content_to_modif = '_'.join(content_to_modif.split())

        if content_to_modif == "///84ck*987_765_kj89kj76--9kj*": break

        if content_to_modif not in lecteur_actuel:
            GAE(erreur_a_afficher= "dictnotfound")
            continue

        if content_to_modif in lecteur_actuel:

            if isinstance(lecteur_actuel[content_to_modif], dict):
                GAE(erreur_a_afficher= "nom_is_dict")
                continue

            if isinstance(lecteur_actuel[content_to_modif], str):

                while True:

                    new_key = nwip("Entrez une nomination : "
                                ).lower().strip()                           
                    new_key = '_'.join(new_key.split())

                    if new_key == "///84ck*987_765_kj89kj76--9kj*": break

                    if new_key == content_to_modif:
                        GAE(erreur_a_afficher= "same_name", m_a = None)
                        continue

                    if new_key in repertoire_reserve:
                        GAE(erreur_a_afficher= "repertoire_res", if_repertoire_res= repertoire_reserve)
                        continue

                    if not new_key:
                        new_key = content_to_modif

                    if any(caractere in new_key for caractere in car_int):
                        GAE(erreur_a_afficher= "car_int")
                        continue
    
                    if new_key in repertoire_reserve:
                        GAE(erreur_a_afficher= "repertoire_res", if_repertoire_res= repertoire_reserve)
                        continue


                    if (new_key in lecteur_actuel
                    and isinstance(lecteur_actuel[new_key], str)
                    and new_key != content_to_modif
                    ):
                    
                        while verif_new_key_exist not in ("y", "n", "o"):
                            verif_new_key_exist = nwip("Cette nomination existe déjà, voulez vous la remplacer ?\n"
                                "Oui = y/o\n"
                                "Non = n\n"
                                ": ").lower().strip()
                            
                            if verif_new_key_exist not in ('y', 'n', 'o'):
                                GAE(erreur_a_afficher= "saisie_invalide")

                    if (new_key in lecteur_actuel
                    and isinstance(lecteur_actuel[new_key], dict)
                    and new_key != content_to_modif
                    ):
                        GAE(erreur_a_afficher= "nom_is_dict")
                        continue

                    if verif_new_key_exist == "n":
                        continue

                    new_value = nwip("Entrez le texte correspondant : ")
                    if new_value == "///84ck*987_765_kj89kj76--9kj*": break

                    if not new_value:
                        new_value = lecteur_actuel[content_to_modif]


                    try:

                        lecteur_actuel.pop(content_to_modif)
                        lecteur_actuel[new_key] = new_value

                        sauvegarder_json(save, lecteur_actuel, lecteur_racine, chemin_json)

                    except Exception:
                        break

                    print("succés")
                    break

def modif_dict_name(chemin_dict, 
                     lecteur_actuel, 
                      ancien_lecteur,
                       contenu_res,
                        car_int,
                         chemin_json, 
                          lecteur_racine):

            if ancien_lecteur is None:
                GAE(erreur_a_afficher= "modif_secure_repertory", m_a = "Impossible de modifier le nom du dictionnaire SOURCE.")
                return chemin_dict

            while True:

                sauvegarde__chemin = chemin_dict
                sauvegarde__lecteur = sauvegarde_lecteur(lecteur_actuel=lecteur_actuel)
                sauvegarde__dictname = lecteur_actuel['_repertoire']
                sauvegarde_value = None

                verif_new_key_exist = None

                new_dict_name = nwip("Nouvelle nomination du dict : ").strip().lower()
                new_dict_name = '_'.join(new_dict_name.split())

                if new_dict_name == "///84ck*987_765_kj89kj76--9kj*": break

                if new_dict_name in ancien_lecteur:

                    if isinstance (ancien_lecteur[new_dict_name], dict):
                        GAE(erreur_a_afficher= "nom_is_dict")
                        continue

                    if isinstance (ancien_lecteur[new_dict_name], str):

                        while verif_new_key_exist not in ("y", "n", "o"):

                            verif_new_key_exist = nwip("Cette nomination existe déjà et pointe vers un contenu str\n" \
                                                        "Voulez vous remplacer ce contenu ?\n"
                                                        "Oui = y\n"
                                                        "Non = n\n"
                                                        ": ").strip().lower()

                            if verif_new_key_exist in ("y", "o"):
                                sauvegarde_value = ancien_lecteur[new_dict_name]
                                break

                            elif verif_new_key_exist == "n":
                                break

                            else:
                                GAE(erreur_a_afficher= "saisie_invalide")

                    if verif_new_key_exist == "n":
                        continue

                if new_dict_name in contenu_res:
                    GAE(erreur_a_afficher= "nom_reserve", if_contenu_res= contenu_res)
                    continue

                if new_dict_name == sauvegarde__dictname:
                    GAE(erreur_a_afficher= "same_name", m_a = None)
                    continue

                if any(x in new_dict_name for x in car_int):
                    GAE(erreur_a_afficher= "car_int", if_car_int= car_int)
                    continue

                if new_dict_name == "":
                    GAE(erreur_a_afficher= "nom_vide")
                    continue            

                else:

                    try:
                        #Modifier le nom du dossier disque correspondant
                        nv_chemin = chemin_dict.with_name(new_dict_name)                        
                        chemin_dict = chemin_dict.rename(nv_chemin)

                    except Exception as erreur:
                        GAE(erreur_a_afficher= "echec_sauvegarde_disque", if_as_erreur= erreur, m_a = None)
                        chemin_dict = sauvegarde__chemin
                        return chemin_dict

                    try:
                        #Changer la valeur de _repertoire, modifier la nomination key du dictionnaire parent.
                        ancien_lecteur[new_dict_name] = ancien_lecteur.pop(sauvegarde__dictname)
                        lecteur_actuel["_repertoire"] = new_dict_name
                        sauvegarder_json(sauvegarde= sauvegarde__lecteur, 
                                        lecteur_actuel= lecteur_actuel,
                                        chemin_json= chemin_json,
                                            lecteur_racine=lecteur_racine)
                        
                    except Exception as erreur:
                        GAE(erreur_a_afficher= "echec_sauvegarde_json", if_as_erreur= erreur, m_a = None)

                        ancien_lecteur[sauvegarde__dictname] = ancien_lecteur.pop(new_dict_name)
                        lecteur_actuel['_repertoire'] = sauvegarde__dictname
                        if sauvegarde_value is not None:
                            ancien_lecteur[new_dict_name] = sauvegarde_value


                        try:
                            #Modifier le nom du dossier disque correspondant                       
                            chemin_dict = chemin_dict.rename(sauvegarde__chemin)

                        except Exception as erreur:
                            GAE(erreur_a_afficher= "echec_sauvegarde_disque", if_as_erreur= erreur, m_a = "Forte probabilité d'une incohérence entre le fichier JSON et l'arborescence DISQUE.")
                            chemin_dict = sauvegarde__chemin

                        return chemin_dict

                    print("succés")
                    return chemin_dict
                    
                    
                


                    #Reaffecter lecteur_actuel et historique apres suppression.


        

        
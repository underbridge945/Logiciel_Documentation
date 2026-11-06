        
        
        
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
        

#Suppression/modification d'un dictionnaire
def suppression_modif_dict(lecteur_actuel, ancien_lecteur):
    
    if ancien_lecteur and lecteur_actuel is ancien_lecteur["_fconfig"]:
        print("Erreur// La modification de ce lecteur n'est pas autorisé.")
        return
    
    choix = input("Suppression - supp\n Modification - modif").lower()
    
    if choix == "modif":
        modif_dict(lecteur_actuel)

        
def modif_dict(lecteur_actuel, repertoire_reserve):
        
        sauvegarde_lecteur_actuel = lecteur_actuel
        
                    
        #Demander la modification à faire
        choix = input("Ajouter une key/value (str) - add\n"
                    "Supprimer une key/value (str) - supp\n"
                    "Modifier une key/value (str) - modif\n"
                    "Modifier le nom du dict - modif -n\n"
                    ":"
                    ).lower().strip()
                    
            #Ajouter une Key/Value
        if choix == "add":

            while True:

                verif_new_key_exist = None

                new_key = input("Entrez une nomination"
                            "Exemple : 'Decription' :\n"
                            ).lower().strip()
                new_key = '_'.join(new_key.split())

                if not new_key:
                     print("La nomination ne peut pas être vide.")
                     continue

                if new_key in repertoire_reserve:
                     print("Impossible d'utiliser cette nomination.")
                     continue


                if new_key in lecteur_actuel and isinstance(lecteur_actuel[new_key], str):

                    while verif_new_key_exist not in ("y", "n", "o"):
                        verif_new_key_exist = input("Cette nomination existe déjà, voulez vous la remplacer ?\n"
                            "Oui = y/o\n"
                            "Non = n\n"
                            ":").lower().strip()
                        
                        if verif_new_key_exist not in ('y', 'n', 'o'):
                            print("Merci d'entrer une saisie valide.")

                if verif_new_key_exist == "n":
                     continue
                                     
                if new_key in lecteur_actuel and isinstance(lecteur_actuel[new_key], dict):
                        print("cette nomination existe déjà et pointe vers un dictionnaire, impossible de la remplacer.")
                        continue
                            
                new_value = input("Entrez le texte correspondant :\n")
                
                lecteur_actuel[new_key] = new_value
                print("Succés")
                break

            #Supprimer une Key/Value
        if choix == "supp":
                
                while True:
                    content_to_delete = input("Entrez la nomination du contenu à supprimer").lower().strip()
                    
                    if content_to_delete in reserve:
                        print("Supression non-autorisé")
                        continue
                        
                    elif content_to_delete in lecteur_actuel:
                        
                        if isinstance(lecteur_actuel[content_to_delete], str):
                            verif_delete_content = input("Confirmez la supression de cette key/value\n"
                                "Oui = y/o\n"
                                "Non = n\n"
                                ":").lower().strip()
                                
                            if verif_delete_content == "n":
                                print("annulé")
                                continue
                            if verif_delete_content in ("y", "o"):
                                lecteur_actuel.pop(content_to_delete)
                                
                        if isinstance(lecteur_actuel[content_to_delete], dict):
                            verif_delete_content = input("Confirmez la supression de cette key/value\n"
                                "//Avertissement//\n"
                                "La suppression de cette nomination entrainera la suppression de toute l'imbrication qui en dépend\n"
                                "Confirmez votre choix\n"
                                "Oui = y/o\n"
                                "Non = n\n"
                                ":"                               ).lower().strip()
                                
                            if verif_delete:
                        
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

















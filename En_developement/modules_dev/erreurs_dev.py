
#Gestion affichage d'erreur
def GAE(erreur_a_afficher,
         if_as_erreur= None,
           if_car_int= None,
            if_contenu_res= None,
                if_repertoire_res= None):


    echec_sauvegarde_json = f"Echec de la sauvegarde JSON:\n{type(if_as_erreur).__name__}:\n{if_as_erreur}"
    echec_sauvegarde_disque = f"Echec de la sauvegarde disque:\n{type(if_as_erreur).__name__}:\n{if_as_erreur}"
    nom_reserve = f"Impossible d'utiliser les nominations suivantes : {if_contenu_res}"
    car_int = f"Le nom ne doit pas contenir de caractère interdits : {if_car_int}"
    repertoire_reserve = f"Impossible d'utiliser les nominations suivantes : {if_repertoire_res}"

    repertoire_erreurs = {

        # GAE(erreur_a_afficher= "dictnotfound")
        "dictnotfound" : "Aucune correspondance.",

        # GAE(erreur_a_afficher= "echec_sauvegarde_json", if_as_erreur= erreur)
        "echec_sauvegarde_json" : echec_sauvegarde_json,

        # GAE(erreur_a_afficher= "echec_sauvegarde_disque", if_as_erreur= erreur)
        "echec_sauvegarde_disque" : echec_sauvegarde_disque,

        # GAE(erreur_a_afficher= "modif_secure_repertory")
        "modif_secure_repertory" : "Impossible de modifier ce lecteur.",

        # GAE(erreur_a_afficher= "nom_reserve", if_contenu_res= contenu_res)
        "nom_reserve" : nom_reserve,

        # GAE(erreur_a_afficher= "repertoire_res", if_repertoire_res= repertoire_reserve)
        "repertoire_res" : repertoire_reserve,

        # GAE(erreur_a_afficher= "car_int", if_car_int= car_int)
        "car_int" : car_int,

        # GAE(erreur_a_afficher= "nom_vide")
        "nom_vide" : "La nomination ne doit pas être vide.",

        # GAE(erreur_a_afficher= "nom_existant")
        "nom_existant" : "Ce nom est déjà utilisé par un dict existant dans ce lecteur.",

        # GAE(erreur_a_afficher= "saisie_invalide")
        "saisie_invalide" : "Saisie invalide.",

        # GAE(erreur_a_afficher= "fiche_existante")
        "fiche_existante" : "Ce nom de fiche existe déjà.",

        # GAE(erreur_a_afficher= "fichier_existant_disque")
        "fichier_existant_disque" : "Ce fichier existe déjà.",

        # GAE(erreur_a_afficher= "nom_is_dict")
        "nom_is_dict" : "cette nomination existe déjà et pointe vers un dictionnaire, impossible de la modifier.",

        # GAE(erreur_a_afficher= "no_back")
        "no_back" : "Retour en arrière impossible.",

        # GAE(erreur_a_afficher= "access_denied")
        "access_denied" : "Accés refusé."
    }

    erreur = repertoire_erreurs[erreur_a_afficher]

    print(f"\nErreur : {erreur}\n")
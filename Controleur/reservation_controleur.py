from modele import reservation_model,utilisateur_model,offre_model

#Bloque si n'existe pas
def verifier_non_existance(resultat,message):
    if resultat is None :
         raise ValueError(message)
    
# bloque si existe Deja
def verifier_existance(resultat,message):
     if resultat is not None :
          raise ValueError(message)

def champs_vide(param1,param2):
    if not all([param1,param2]):
        raise ValueError("Champs vide , veuillez remplis tous les champs")
    

def nouvelle_reserv(role_utilisateur,nom_offre,mail_client):
    if not role_utilisateur:
          raise ValueError("Veuillez indiquez votre status !")

    if role_utilisateur == 'client' or role_utilisateur is None:
         raise ValueError("Vous n'avez pas le niveau requis pour executer cette action")
     
    champs_vide(nom_offre,mail_client)

    client = utilisateur_model.utilisateur_deja_enregistrer(mail_client)
    verifier_non_existance(client,"Attention,cette reservation ne peut etre faite au nom de ce client , car il n'est pas enregistrer !")
    offre = offre_model.offre_existe_deja(nom_offre)
    verifier_non_existance(offre,"Attention,cette reservation ne peut etre faite pour cette offre, car elle n'est pas enregistrer !")

    reservation_model.ajouter_resevation(nom_offre,mail_client)

def supprimer_reserv(role_utilisateur,mail_client,nom_offre):
    if not role_utilisateur:
          raise ValueError("Veuillez indiquez votre status !")

    if role_utilisateur == 'client' or role_utilisateur is None:
         raise ValueError("Vous n'avez pas le niveau requis pour executer cette action")
     
    champs_vide(mail_client,nom_offre)
    
    resev = reservation_model.id_reservation(mail_client,nom_offre)
    if resev is None :
        raise ValueError("cette reservation ne peut etre supprimer car pas enregistrer !")

    reservation_model.supprimer_reservation(mail_client,nom_offre)

def modifier_reserv(role_utilisateur,mail_client_actuelle,nom_offre_actuelle,status,nouveau_mail,nom_nouvelle_offre):
    if not role_utilisateur:
          raise ValueError("Veuillez indiquez votre status !")

    if role_utilisateur == 'client' or role_utilisateur is None:
         raise ValueError("Vous n'avez pas le niveau requis pour executer cette action")
     
    champs_vide(mail_client_actuelle,nom_offre_actuelle)

    dico = {}

    if status :
        if status not in ('en attente','confirme','annuler'):
            raise ValueError("Veuillez un status valide : soit, en attente ou confirme ou annuler")
        dico["status"] = status
    if nom_nouvelle_offre and nom_nouvelle_offre != nom_offre_actuelle :
        id_offre = offre_model.id_offre(nom_nouvelle_offre)
        if id_offre is None :
            raise ValueError("Attention,cette reservation ne peut etre modifier  pour cette offre, car l'offre n'est pas enregistrer !")
        dico["id_offre"] = id_offre
    if nouveau_mail and nouveau_mail != mail_client_actuelle :
         id_client = utilisateur_model.id_client(nouveau_mail)
         if id_client is None :
            raise ValueError("Attention,cette reservation ne peut etre modifier pour ce client, car il n'est pas enregistrer !")
         dico["id_client"] = id_client

    if not dico :
        print("Aucune modification apporter !")
        return
    
    reservation_model.modifier_reservation(dico,mail_client_actuelle,nom_offre_actuelle)
         

def afficher_reserv():

    reserv = reservation_model.afficher_reservation()

    return reserv

def chercher_reserv(mail_client,nom_offre):
    champs_vide(mail_client,nom_offre)
    resev = reservation_model.reservation_existe(mail_client,nom_offre)
    verifier_non_existance(resev,"Reservation Non enregistrer !")

    client = utilisateur_model.utilisateur_deja_enregistrer(mail_client)
    verifier_non_existance(client,"Attention,client non enregistrer !")
    offre = offre_model.offre_existe_deja(nom_offre)
    verifier_non_existance(offre,"Attention,offre non enregistrer !")

    reservation = reservation_model.rechercher_reservation(mail_client,nom_offre)
    return reservation





    

    
     

    
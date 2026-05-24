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
          raise ValueError("Vous ne pouvez pas faire de reservation")
         
    champs_vide(nom_offre,mail_client)

    reservation = reservation_model.reservation_deja_existante(mail_client,nom_offre)
    verifier_existance(reservation,"Attention,Vous ne pouvez pas reserver deux fois la meme offre !")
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

def modifier_reserv(role_utilisateur,mail_client_actuelle,nom_offre_actuelle,status_atuel,nouveau_status,nouveau_mail,nom_nouvelle_offre):
    if not role_utilisateur:
          raise ValueError("Veuillez indiquez votre status !")

    if role_utilisateur == 'client' or role_utilisateur is None:
         raise ValueError("Vous n'avez pas le niveau requis pour executer cette action")
     
    champs_vide(mail_client_actuelle,nom_offre_actuelle)

    dico = {}

    if status_atuel != nouveau_status :
        if nouveau_status not in ('en attente','confirme','annuler') :
            raise ValueError("Veuillez entrez un status valide : soit, en attente ou confirme ou annuler")
        dico["status"] = nouveau_status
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

def annuler_reservation(role,mail_client,nom_offre):

    if not role:
         raise ValueError("Vous n'avez pas le niveau requis pour executer cette action")
    
    champs_vide(mail_client,nom_offre)
    resev = reservation_model.id_reservation(mail_client,nom_offre)
    verifier_non_existance(resev,"Reservation Non enregistrer !")
    
    reservation = reservation_model.rechercher_reservation(mail_client,nom_offre)
    if reservation[6] == 'annuler':
        raise ValueError("Cette reservation a deja ete annuler !")

    disco = {
        "status":'annuler'
    }
    
    reservation_model.modifier_reservation(disco,mail_client,nom_offre)   
         

def afficher_reserv():
    reserv = reservation_model.afficher_reservation()
    if not reserv:
        return []
    reserv_confirm = []
    for booking in reserv :
        reserv_confirm.append(
            {
                "offre":booking[1],
                "prix":booking[2],
                "depart":booking[3],
                "retour":booking[4],
                "date_reservation":booking[5],
                "status":booking[6],
                "nom_client":booking[7],
                "prenom":booking[8],
                "tel":booking[9],
                "mail":booking[10]
            }
        )
    return reserv_confirm

def chercher_reserv(mail_client,nom_offre):
    champs_vide(mail_client,nom_offre)
    resev = reservation_model.id_reservation(mail_client,nom_offre)
    verifier_non_existance(resev,"Reservation Non enregistrer !")

    client = utilisateur_model.utilisateur_deja_enregistrer(mail_client)
    verifier_non_existance(client,"Attention,client non enregistrer !")
    offre = offre_model.offre_existe_deja(nom_offre)
    verifier_non_existance(offre,"Attention,offre non enregistrer !")

    reservation = reservation_model.rechercher_reservation(mail_client,nom_offre)
    return reservation

def reservations_client(mail_client):
    if not mail_client:
        raise ValueError("Champs vide , veuillez remplis tous les champs")
    client = utilisateur_model.utilisateur_deja_enregistrer(mail_client)
    verifier_non_existance(client,"Attention,client non enregistrer !")

    reservations = reservation_model.reservation_client(mail_client)
    if reservations is None:
        return []
    resev = []
    for booking in reservations :
        resev.append(
            {
                "id":booking[0],
                "offre":booking[1],
                "prix":booking[2],
                "depart":booking[3],
                "retour":booking[4],
                "date_reservation":booking[5],
                "status":booking[6],
                "nom_client":booking[7],
                "prenom":booking[8],
                "tel":booking[9],
                "mail":booking[10]

            }
        )
    
    return resev

def historiques_resevation(mail_client):
    if not mail_client:
        raise ValueError("Champs vide , veuillez remplis tous les champs")
    client = utilisateur_model.utilisateur_deja_enregistrer(mail_client)
    verifier_non_existance(client,"Attention,client non enregistrer !")
    
    hist = reservation_model.historique_reservation(mail_client)
    if not hist:
        return []
    historique = []

    for history in hist:
        historique.append(
            {
                "id":history[0],
                "offre":history[1],
                "prix":history[2],
                "depart":history[3],
                "retour":history[4],
                "date_reservation":history[5],
                "status":history[6],
                "nom_client":history[7],
                "prenom":history[8],
                "tel":history[9],
                "mail":history[10]

            }
        )
    return historique

def historique_client():
 
    hist = reservation_model.historiques_clients()
    if not hist:
        return []
    historique = []

    for history in hist:
        historique.append(
            {
                "id":history[0],
                "offre":history[1],
                "prix":history[2],
                "depart":history[3],
                "retour":history[4],
                "date_reservation":history[5],
                "status":history[6],
                "nom_client":history[7],
                "prenom":history[8],
                "tel":history[9],
                "mail":history[10]

            }
        )
    
    return historique






    

    
     

    
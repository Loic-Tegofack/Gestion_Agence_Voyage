from modele import utilisateur_model
import hashlib

def ajout_client(nom,prenom,mail,tel,mdp):

    if not all([nom ,prenom,mail,mdp,tel]):
        raise ValueError("Champs vide , veuillez remplir tous les  champs !")
    
    exite = utilisateur_model.utilisateur_deja_enregistrer(mail)

    if exite is not None :
        raise ValueError("Utilisateur deja enregistre")

    mdp_hache = hashlib.sha256(mdp.encode()).hexdigest()

    if nom.lower() == prenom.lower() :
        raise ValueError("Le nom doit etre different du Prenom")
    
    if not tel.isdigit():
        raise ValueError("Le numéro de contact ne doit contenir que des chiffres.")

    utilisateur_model.ajout_utilisateur(nom,prenom,mail,tel,mdp_hache,role='client')

def ajouter_personnel(nom,prenom,mail,tel,mdp,role_utilisateur):
    if not all([nom ,prenom,mail,mdp,tel,role_utilisateur]):
        raise ValueError("Champs vide , veuillez remplir tous les  champs !")
    
    if role_utilisateur == 'client' or role_utilisateur is None:
        raise ValueError("Vous n'avez pas le niveau requis pour executer cette action")
    
    exite = utilisateur_model.utilisateur_deja_enregistrer(mail)

    if exite is not None :
        raise ValueError("Utilisateur deja enregistre")

    mdp_hache = hashlib.sha256(mdp.encode()).hexdigest()

    if nom.lower() == prenom.lower() :
        raise ValueError("Le nom doit etre different du Prenom")
    
    if not tel.isdigit():
        raise ValueError("Le numéro de contact ne doit contenir que des chiffres.")

    utilisateur_model.ajout_utilisateur(nom,prenom,mail,tel,mdp_hache,role='personnel')


def supprimer_client(role_utilisateur,mail):
    if not role_utilisateur:
          raise ValueError("Veuillez indiquez votre status !")

    if role_utilisateur == 'client' or role_utilisateur is None:
         raise ValueError("Vous n'avez pas le niveau requis pour executer cette action")

    if not mail :
        raise ValueError("Champs vide , veuillez renseigner le mail du client !")

    exite = utilisateur_model.utilisateur_deja_enregistrer(mail)

    if exite is None :
        raise ValueError(" Action impossible : Utilisateur Non enregistre")
    
    utilisateur_model.supprimer_utilisateur(mail)


def listes_client(role_utilisateur):
    if not role_utilisateur:
          raise ValueError("Veuillez indiquez votre status !")

    if role_utilisateur == 'client' or role_utilisateur is None:
         raise ValueError("Vous n'avez pas le niveau requis pour executer cette action")
     
    listes = utilisateur_model.liste_clients()
    if not listes:
        return []
    clients = []
    for custom in listes:
        clients.append(
            {
                "nom":custom[1],
                "prenom":custom[2],
                "mail":custom[3],
                "tel":custom[4]
            }
        )

    return clients

def rechercher_un_client(mail,role_utilisateur):
    if not role_utilisateur:
          raise ValueError("Veuillez indiquez votre status !")
     
    if not mail :
        raise ValueError("Champs vide , veuillez renseigner le mail du client !")

    exite = utilisateur_model.utilisateur_deja_enregistrer(mail)

    if exite is None :
        raise ValueError(" ce Client n'est pas enregistrer")
    
    customer = utilisateur_model.rechercher_client(mail)
    if not customer :
        return None
    client = {
        "nom":customer[1],
        "prenom":customer[2],
        "mail":customer[3],
        "tel":customer[4],
        "mdp":customer[5],
        "role":customer[6]
    }
    return client

def modifier_client(role_utilisateur,nom,prenom,mail_actuelle,nouveau_mail,tel,mdp):
    if not role_utilisateur:
          raise ValueError("Veuillez indiquez votre status !")

     
    disco = {}
    if not mail_actuelle :
        raise ValueError("Champs vide , veuillez renseigner le mail du client !")

    exite = utilisateur_model.utilisateur_deja_enregistrer(mail_actuelle)

    if exite is None :
        raise ValueError(" ce Client n'est pas enregistrer")
    
    if nom :
        disco["nom"] = nom
    if prenom :
        disco["prenom"] = prenom
    if nouveau_mail and mail_actuelle != nouveau_mail :
        disco["mail"] = nouveau_mail
    if tel: 
       if not tel.isdigit() :
             raise ValueError("Le numéro de contact ne doit contenir que des chiffres.")
       else:
             disco["tel"] = tel
    if mdp:
        mdp_hache = hashlib.sha256(mdp.encode()).hexdigest()
        disco['mdp'] = mdp_hache

    
    if not disco:
        print("aucune modif apporte")
        return

    utilisateur_model.modifier_client(disco,mail_actuelle)


     

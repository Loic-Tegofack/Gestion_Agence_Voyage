from modele import transport_model

# bloque si n'existe PAS
def verifier_non_existance(resultat,message):
    if resultat is None :
         raise ValueError(message)
    
# bloque si existe Deja
def verifier_existance(resultat,message):
     if resultat is not None :
          raise ValueError(message)

def champ_vide(param,message):
     if not param:
        raise ValueError(message)

def enregistrer_transp(role_utilisateur,type,capacite,prix,matricule):
     prix_transp = 0
     if not role_utilisateur:
          raise ValueError("Veuillez indiquez votre status !")

     if role_utilisateur == 'client' or role_utilisateur is None:
         raise ValueError("Vous n'avez pas le niveau requis pour executer cette action")
     
     if not all([type,capacite,prix,matricule]):
        raise ValueError("Champs vide , veuillez remplir tous les  champs !")
     transp = transport_model.transp_deja_enregistrer(matricule)
     verifier_existance(transp,"ce moyen de transport est deja enregistrer !")
     
     if not capacite.isdigit() :
         raise ValueError("LA Capacite du vehicule doit etre un nombre strictement positif !")
     try :
         prix_transp = float(prix.replace(',', '.'))

     except Exception as e :
         raise ValueError("Le prix doit être un nombre valide (ex: 15.50)")
     
     if prix_transp <= 0:
                raise ValueError("Le prix doit être un nombre strictement positif")     
     
     transport_model.ajouter_transport(type,int(capacite),prix_transp,matricule)

def supprimer_transp(role_utilisateur,matricule):
    if not role_utilisateur:
          raise ValueError("Veuillez indiquez votre status !")

    if role_utilisateur == 'client' or role_utilisateur is None:
         raise ValueError("Vous n'avez pas le niveau requis pour executer cette action")
     
    champ_vide(matricule,"champs obligatoire ,Veuillez renseigner le matricule du vehicule a supprimer")
    veh = transport_model.transp_deja_enregistrer(matricule)
    verifier_non_existance(veh,"Attention,cette action est impossible car ce moyen de transport n'est pas enregistre !")
     
    transport_model.supprimer_transport(matricule)

def modifier_transp(role_utilisateur,type,capacite,prix,ancien_matricule,nouveau_matricule):
    if not role_utilisateur:
          raise ValueError("Veuillez indiquez votre status !")

    if role_utilisateur == 'client' or role_utilisateur is None:
         raise ValueError("Vous n'avez pas le niveau requis pour executer cette action")
     
    dico = {}

    champ_vide(ancien_matricule,"champs obligatoire ,Veuillez renseigner le matrciule actuelle du vehicule")
    veh = transport_model.transp_deja_enregistrer(ancien_matricule)
    verifier_non_existance(veh,"Attention,cette action est impossible car ce moyen de transport n'est pas enregistre !")

    if type :
          dico["type"] = type
    if capacite :
       if capacite < 0 or capacite == 0 :
          raise ValueError("La capacite du moyen de transport doit etre un nombre  strictement positif")
       else:
               dico["capacite"] = int(capacite)
    if prix :
          if prix <0:
                raise ValueError (" Attention ,le prix doit etre un nombre positif ")
          else:
               dico["prix"] = float(prix)
    if nouveau_matricule and ancien_matricule != nouveau_matricule:
          dico["matricule"] = nouveau_matricule
    if not dico :
        print("aucune modification appliquer")
        return
     
    transport_model.modifier_transport(dico,ancien_matricule)

def afficher_transp(role_utilisateur):
    if not role_utilisateur:
          raise ValueError("Veuillez indiquez votre status !")

    if role_utilisateur == 'client' or role_utilisateur is None:
         raise ValueError("Vous n'avez pas le niveau requis pour executer cette action")
     
    transps = transport_model.afficher_transport()
    if not transps:
         raise ValueError("Aucun Transports n'a ete enregistre")
    disc = []
    for transports in transps:
          disc.append(
               {
                    "type":transports[1],
                    "capacite":transports[2],
                    "prix":transports[3],
                    "matricule":transports[4]
               }
          )

    return disc

#filtre les transport par type
def filter_transports(type_,matricule):
     champ_vide(matricule,"champs obligatoire ,Veuillez renseigner le matricule du vehicule")
     veh = transport_model.transp_deja_enregistrer(matricule)
     verifier_non_existance(veh,"Attention,moyen de transport non enregistre !")

     transp = transport_model.filtrer_transport(type_)
     return transp


    
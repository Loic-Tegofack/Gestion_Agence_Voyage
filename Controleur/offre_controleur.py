from modele import offre_model,destination_model,transport_model
from datetime import date , datetime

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
          
          
def creer_offre(nom,prix,depart,retour,ville,matricule,role_utilisateur):
    prix_offre = None

    if not role_utilisateur:
          raise ValueError("Veuillez indiquer votre statut !")
    
    if role_utilisateur == 'client' or role_utilisateur is None:
         raise ValueError("Vous n'avez pas le niveau requis pour  exécuter cette action")

    if not all([nom,prix,depart,retour,ville,matricule]):
         raise ValueError("Champs vide , veuillez remplir tous les  champs !")
     
    depart_ = datetime.strptime(depart,"%Y-%m-%d").date()
    retour_ = datetime.strptime(retour,"%Y-%m-%d").date()

    if depart_ < date.today():
         raise ValueError("Veuillez saisir une date de  départ valide !")
    if depart_ >= retour_ :
         raise ValueError("La date de retour ne peut être antérieure à la date de  départ ")
     
    if float(prix)<= 0 :
         raise ValueError("Le prix de l'offre doit  être un nombre  strictement positif")
    else:
         prix_offre = float(prix)
     
    if retour < depart :
         raise ValueError("Veuillez saisir une date de retour valide !")
          
    existe = offre_model.offre_existe_deja(nom)
    verifier_existance(existe,"Offre déjà enregistrée")
    
    destination_exite = destination_model.dest_exist(ville)
    verifier_non_existance(destination_exite,"Cette Destination n'est pas  enregistrée, veuillez l'ajouter pour continuer !")

    transp = transport_model.transp_deja_enregistrer(matricule)
    verifier_non_existance(transp,"Ce moyen de transport n'est pas  enregistrée, veuillez l'ajouter pour continuer !")

    offre_model.ajouter_offre(nom,prix_offre,depart,retour,ville,matricule)
    

def supprimer_offre(nom,role_utilisateur):
     if not role_utilisateur:
          raise ValueError("Veuillez indiquer votre statut !")
     if role_utilisateur == 'client' or role_utilisateur is None:
         raise ValueError("Vous n'avez pas le niveau requis pour  exécuter  cette action")
     
     champ_vide(nom,"champs obligatoire ,Veuillez renseigner le nom de l'offre")
     existe = offre_model.offre_existe_deja(nom)
     verifier_non_existance(existe,"Offre non enregistrée,opération impossible !")

     offre_model.supprimer_offre(nom)


def mettre_offre_a_jour(nom_actuelle,nouveau_nom,prix,depart,retour,ville,matricule,role_utilisateur):
     prix_offre = None

     if not role_utilisateur:
          raise ValueError("Veuillez indiquer votre statut !")

     if role_utilisateur == 'client' or role_utilisateur is None:
         raise ValueError("Vous n'avez pas le niveau requis pour exécuter cette action")
     
     champ_vide(nom_actuelle,"champs obligatoires ,Veuillez renseigner le nom actuel de l'offre  à  modifier")
     existe = offre_model.offre_existe_deja(nom_actuelle)
     verifier_non_existance(existe,"Offre non enregistrée,opération impossible !")
     offre = offre_model.rechercher_offre(nom_actuelle)
     date_depart_offre = datetime.strptime(offre[3], "%Y-%m-%d").date()

     Maj = {}

     if nouveau_nom:
          if nouveau_nom and nouveau_nom.strip().lower() != nom_actuelle.strip().lower() :
               Maj["nom"] = nouveau_nom

     if prix:
        if prix<=0 :
               raise ValueError("Le prix de l'offre doit être  un nombre  strictement positif")
        else:
               prix_offre = float(prix)
               Maj["prix"] = prix_offre
     
     if depart :
          depart_ = datetime.strptime(depart,"%Y-%m-%d").date()
          if depart_ < date.today()  :
               raise ValueError("Veuillez saisir une date de départ valide !")
          Maj['date_depart'] = depart
     
     if retour:
          retour_ = datetime.strptime(retour,"%Y-%m-%d").date()
          if retour_ < date.today() or retour_ < date_depart_offre:
               raise ValueError("Veuillez saisir une date de retour valide ! !")
          Maj['date_retour'] = retour
          
     if retour and depart :
       depart_ = datetime.strptime(depart,"%Y-%m-%d").date()
       retour_ = datetime.strptime(retour,"%Y-%m-%d").date()

       if depart_ < date.today():
         raise ValueError("Veuillez saisir une date de depart valide !")
       if depart_ >= retour_  or retour_ < date.today():
         raise ValueError("La date de retour ne peut etre anterieure a la date de depart")
       
       Maj["date_retour"] = retour
       Maj["date_depart"] = depart
      
   

     if ville :
          destination_exite = destination_model.dest_exist(ville)
          verifier_non_existance(destination_exite,"Cette Destination n'est pas  enregistrée, veuillez l'ajouter pour continuer !")

          id_ville = destination_model.id_destination(ville)
          Maj["id_destination"] = id_ville
     if matricule:
          transp = transport_model.transp_deja_enregistrer(matricule)
          verifier_non_existance(transp,"Ce moyen de transport n'est pas  enregistrée, veuillez l'ajouter pour continuer !")

          id_transp = transport_model.id_transp(matricule)
          Maj["id_transport"] = id_transp
      
     if not Maj :
        print("aucune modif apporte")
        return
     
     offre_model.modifier_offre(Maj,nom_actuelle)
    
def afficher_offre():
     offres = []
     affiche = offre_model.afficher_offre()
     if not affiche:
          raise ValueError("Aucune Offre n'a encore  été ajoutée !")
     for offre in affiche :
          offres.append( {
               "id":offre[0],
               "nom":offre[1],
               "prix_offre":offre[2],
               "depart":offre[3],
               "retour":offre[4],
               "ville":offre[5],
               "pays":offre[6],
               "type_transport":offre[7],
               "prix_transport" :offre[8],
               "matricule":offre[9]
          } )

     return offres

def rechercher_offre(nom):
     if not nom :
          raise ValueError("champs obligatoire ,Veuillez renseigner le nom de l'offre")
     offre = offre_model.rechercher_offre(nom)

     return offre

#filtre les offres par prix , date_depart et destination
def trie_offre(prix,date_depart,destination):
     dico = {}

     if prix :
          dico["prix"] = prix
     if date_depart :
          dico["date_depart"] = date_depart
     if destination:
          dico["destination"] = destination
     if not dico :
        print("aucun filtre appliquer")
        return
     
     offres = offre_model.filtre_offres(dico)
     
     return offres
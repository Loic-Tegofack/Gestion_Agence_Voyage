from modele import offre_model,destination_model,transport_model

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
    
    if not role_utilisateur:
          raise ValueError("Veuillez indiquez votre status !")
    
    if role_utilisateur == 'client' or role_utilisateur is None:
         raise ValueError("Vous n'avez pas le niveau requis pour executer cette action")

    if not all([nom,prix,depart,retour,ville,matricule]):
         raise ValueError("Champs vide , veuillez remplir tous les  champs !")
          
    existe = offre_model.offre_existe_deja(nom)
    verifier_existance(existe,"Offre deja enregistre")
    
    destination_exite = destination_model.dest_exist(ville)
    verifier_non_existance(destination_exite,"Cette Destination n'est pas enregrister , veuillez l'ajouter pour continuer !")

    transp = transport_model.transp_deja_enregistrer(matricule)
    verifier_non_existance(transp,"Ce moyen de transport n'est pas enregrister , veuillez l'ajouter pour continuer !")

    offre_model.ajouter_offre(nom,prix,depart,retour,ville,matricule)

def supprimer_offre(nom,role_utilisateur):
     if not role_utilisateur:
          raise ValueError("Veuillez indiquez votre status !")
     if role_utilisateur == 'client' or role_utilisateur is None:
         raise ValueError("Vous n'avez pas le niveau requis pour executer cette action")
     
     champ_vide(nom,"champs obligatoire ,Veuillez renseigner le nom de l'offre")
     existe = offre_model.offre_existe_deja(nom)
     verifier_non_existance(existe,"Offre non enregistrer ,operation impossible !")

     offre_model.supprimer_offre(nom)

def mettre_offre_a_jour(nom_actuelle,nouveau_nom,prix,depart,retour,ville,matricule,role_utilisateur):

     if not role_utilisateur:
          raise ValueError("Veuillez indiquez votre status !")

     if role_utilisateur == 'client' or role_utilisateur is None:
         raise ValueError("Vous n'avez pas le niveau requis pour executer cette action")
     
     champ_vide(nom_actuelle,"champs obligatoire ,Veuillez renseigner la nom actuelle de l'offre a modifier")
     existe = offre_model.offre_existe_deja(nom_actuelle)
     verifier_non_existance(existe,"Offre non enregistrer ,operation impossible !")

     Maj = {}

     if nouveau_nom :
          Maj["nom"] = nouveau_nom
     if prix :
          Maj["prix"] = prix
     if depart :
          Maj["date_depart"] = depart
     if retour :
          Maj["date_retour"] = retour
     if ville :
          destination_exite = destination_model.dest_exist(ville)
          verifier_non_existance(destination_exite,"Cette Destination n'est pas enregrister , veuillez l'ajouter pour continuer !")

          id_ville = destination_model.id_destination(ville)
          Maj["id_destination"] = id_ville
     if matricule:
          transp = transport_model.transp_deja_enregistrer(matricule)
          verifier_non_existance(transp,"Ce moyen de transport n'est pas enregrister , veuillez l'ajouter pour continuer !")

          id_transp = transport_model.id_transp(matricule)
          Maj["id_transport"] = id_transp
      
     if not Maj :
        print("aucune modif apporte")
        return
     
     offre_model.modifier_offre(Maj,nom_actuelle)
    
def afficher_offre():
     offres = []
     affiche = offre_model.afficher_offre()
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
     champ_vide(nom,"champs obligatoire ,Veuillez renseigner le nom de l'offre")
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
          

     
     

    

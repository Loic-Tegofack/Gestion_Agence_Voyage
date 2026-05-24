from modele import destination_model

# bloque une action si le resultat est None 
def verifier_non_existance(resultat,message):
    if resultat is None :
         raise ValueError(message)
    
# bloque une action si le resultat different de None pour eviter une redondance
def verifier_existance(resultat,message):
     if resultat is not None :
          raise ValueError(message)

def champ_vide(param,message):
     if not param:
        raise ValueError(message)

def creer_destination(role_utilisateur,ville,pays,description=None):
     if not role_utilisateur:
          raise ValueError("Veuillez indiquer votre statut !")
     if role_utilisateur == 'client' or role_utilisateur is None :
         raise ValueError("Vous n'avez pas le niveau requis pour exécuter cette action")
     if not all([ville,pays]):
         raise ValueError("Champs vide , veuillez remplir tous les  champs !")
     
     dest = destination_model.dest_exist(ville)
     verifier_existance(dest,"cette destination existe déjà !")

     destination_model.ajouter_destination(ville,pays,description)
     
def effacer_destination(role_utilisateur,ville):

    if not role_utilisateur:
          raise ValueError("Veuillez indiquer votre statut !")
    if role_utilisateur == 'client' or role_utilisateur is None :
         raise ValueError("Vous n'avez pas le niveau requis pour exécuter cette action")
    champ_vide(ville,"champs obligatoires ,Veuillez renseigner la ville de destination")
    dest = destination_model.dest_exist(ville)
    verifier_non_existance(dest,"Action impossible, car cette destination n'est pas enregistrée!")

    destination_model.supprimer_destination(ville)

def modifier_dest(role_utilisateur,ville_actuelle,nouvelle_ville,pays_actuelle,nouveau_pays,description = None):

    if not role_utilisateur:
          raise ValueError("Veuillez indiquer votre statut !")
    if role_utilisateur == 'client' or role_utilisateur is None :
         raise ValueError("Vous n'avez pas le niveau requis pour exécuter cette action")

    if not all([ville_actuelle,pays_actuelle]):
         raise ValueError("Champs vide , veuillez remplir tous les  champs !")

    dest = destination_model.dest_exist(ville_actuelle)
    verifier_non_existance(dest,"Action impossible, car cette destination n'est pas enregistrée!")
    dico = {}

    if nouvelle_ville:
        dico["ville"] = nouvelle_ville

    if nouveau_pays and pays_actuelle != nouveau_pays :
        dico["pays"] = nouveau_pays
    
    if description:
       dico["description"] = description

    if not dico :
        print("aucune modif apporte")
        return
    destination_model.modifier_destination(dico,ville_actuelle)

def afficher_dest():
    dest = destination_model.afficher_destination()
    disc = []
    for destination in dest:
        disc.append(
            {
                "ville":destination[1],
                "pays":destination[2],
                "description":destination[3]
            }
        )

    return disc

def chercher_dest(ville):
    champ_vide(ville,"champs obligatoire ,Veuillez renseigner la ville de destination")
    dest = destination_model.dest_exist(ville)
    verifier_non_existance(dest,"Destination non enregistrée!")

    trouver = destination_model.rechercher_destination(ville)
    return trouver

#filtrer les destinations par pays
def filtre_dest(pays):
    champ_vide(pays,"champs obligatoire ,Veuillez renseigner le pays de destination")
    dest = destination_model.filtre_dest(pays)
    if dest is None :
        print("aucune destination trouvée")
        return
    return dest 
              
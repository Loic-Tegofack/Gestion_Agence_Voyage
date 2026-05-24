from Databases import shema_sql
from Controleur import utilisateur_controleur
from modele import utilisateur_model
import hashlib

class Connection:

    def __init__(self,bd):
        self.bd = shema_sql.connexion(bd)
        self.infos_utilisateur = None

    def connexion (self,mail,mdp):

        if self.infos_utilisateur is not None :
            return
        
        if not all([mail,mdp]):
            raise ValueError("Champs obligatoires , veuillez entre vos identifiants !")
        
        existe = utilisateur_model.utilisateur_deja_enregistrer(mail)
        if existe is None :
            raise ValueError("Cette utilisateur n'es pas enregister , Veuillez Creer un compte")
        
        mdp_hache = hashlib.sha256(mdp.encode()).hexdigest()
        utilisateur = utilisateur_controleur.rechercher_un_client(mail,"personnel")

        if mdp_hache != utilisateur["mdp"] :
            raise ValueError("Mot de passe Incorrect !")
        
        if utilisateur:
          self.infos_utilisateur = {
              "nom":utilisateur['nom'],
              "prenom":utilisateur['prenom'],
              "mail":utilisateur['mail'],
              "role":utilisateur['role']
          }

        return self.infos_utilisateur #retourne les infos de l'utilisateur connecter, vaut None si personne n'es connecter !
    
    def deconnexion(self):
        self.infos_utilisateur = None
        return





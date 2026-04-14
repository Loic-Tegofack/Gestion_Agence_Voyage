from Databases import shema_sql

con = shema_sql.connexion("agence")
curseur = con.cursor()

def ajout_utilisateur(nom,prenom,mail,tel,mdp,role):
    curseur.execute(
        """
        INSERT INTO Utilisateur (nom,prenom,mail,tel,mdp,role) VALUES (?,?,?,?,?,?)
        """,(nom,prenom,mail,tel,mdp,role)

    )
    con.commit()

def supprimer_utilisateur(mail):
    curseur.execute(
        """
        DELETE FROM Utilisateur WHERE mail = ?
        """,( mail,)

    )
    con.commit()


def liste_clients():
    curseur.execute(
        """
        SELECT id ,nom , prenom , mail ,tel  FROM Utilisateur WHERE role = 'client'
        """

    )
    resultat = curseur.fetchall()
    return resultat

def rechercher_client(mail):
    curseur.execute(
        """
        SELECT  id , nom , prenom , mail ,tel , mdp, role  FROM Utilisateur WHERE mail = ?
        """,(mail,)

    )
    resultat = curseur.fetchone()
    return resultat


def modifier_client(disco,mail):
    for champ , valeur in disco.items() :
        curseur.execute(
        f"""
        UPDATE Utilisateur SET {champ} = ?  WHERE mail = ?
        """,(valeur,mail)

    )
    con.commit()

def utilisateur_deja_enregistrer(mail):
    curseur.execute(
        """
        SELECT 1 FROM Utilisateur WHERE mail = ?
        """,(mail,)

    )
    resultat = curseur.fetchone()
    return resultat[0] if resultat else None

def id_client(mail):
    curseur.execute(
        """
        SELECT id FROM Utilisateur WHERE mail = ?
        """,(mail,)

    )
    resultat = curseur.fetchone()
    return resultat[0] if resultat else None


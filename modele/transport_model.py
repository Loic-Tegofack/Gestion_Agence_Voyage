from Databases import shema_sql

con = shema_sql.connexion("agence")
curseur = con.cursor()

def ajouter_transport(type,capacite,prix,matricule):
    curseur.execute(
        """
        INSERT INTO Transport (type,capacite,prix,matricule) VALUES (?,?,?,?)
        """,(type,capacite,prix,matricule)

    )
    con.commit()

def supprimer_transport(matricule):
    curseur.execute(
        """
        DELETE FROM Transport WHERE matricule = ?
        """,(matricule,)

    )
    con.commit()

def afficher_transport():
    curseur.execute(
        """
        SELECT id , type , capacite , prix , matricule  FROM Transport
        """

    )
    affiche = curseur.fetchall()
    return affiche

def rechercher_transport(matricule):
    curseur.execute(
        """
        SELECT id , type , capacite , prix , matricule  FROM Transport WHERE matricule = ?
        """,(matricule,)

    )
    result = curseur.fetchone()
    return result

def filtrer_transport(type):
    curseur.execute(
        """
        SELECT id , type , capacite , prix , matricule  FROM Transport WHERE type = ?
        """,(type,)

    )
    result = curseur.fetchone()
    return result


def modifier_transport(disco,matricule):
    for champ , valeur in disco.items() :
        curseur.execute(
        f"""
        UPDATE Transport SET {champ} = ?  WHERE matricule = ?
        """,(valeur,matricule)

    )
    con.commit()

def transp_deja_enregistrer(matricule):
    curseur.execute(
        """
        SELECT 1 FROM Transport WHERE matricule = ?
        """,(matricule,)

    )
    resultat = curseur.fetchone()
    return resultat[0] if resultat else None

def id_transp(matricule):
    curseur.execute(
        """
        SELECT id FROM Transport WHERE matricule = ?
        """,(matricule,)

    )
    resultat = curseur.fetchone()
    return resultat[0] if resultat else None

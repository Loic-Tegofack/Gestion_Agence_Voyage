from Databases import shema_sql

con = shema_sql.connexion("agence")
curseur = con.cursor()

def ajouter_destination(ville,pays,description = None):
    curseur.execute(
        """
        INSERT INTO Destination (ville,pays,description) VALUES (?,?,?)
        """,(ville,pays,description)

    )
    con.commit()

def supprimer_destination(ville):
    id = id_destination(ville)
    curseur.execute(
        """
        DELETE FROM Destination WHERE id = ?
        """,(id,)

    )
    con.commit()

def id_destination(ville) :
    curseur.execute(
        """
        SELECT id FROM Destination WHERE ville = ?
        """,(ville,)

    )
    id = curseur.fetchone()
    return id[0]

def afficher_destination():
    curseur.execute(
        """
        SELECT id , ville , pays , description FROM Destination 
        """

    )
    affiche = curseur.fetchall()
    return affiche

def rechercher_destination(ville):
    id = id_destination(ville)
    curseur.execute(
        """
        SELECT id , ville , pays ,description  FROM Destination WHERE id = ?
        """,(id,)

    )
    result = curseur.fetchone()
    return result

def modifier_destination(disco,ville):
    id = id_destination(ville)
    for champ , valeur in disco.items() :
        curseur.execute(
        f"""
        UPDATE Destination SET {champ} = ?  WHERE id = ?
        """,(valeur,id)

    )
    con.commit()

def dest_exist(ville):
    curseur.execute(
        """
        SELECT 1 FROM Destination WHERE ville = ?
        """,(ville,)

    )
    resultat = curseur.fetchone()
    return resultat[0] if resultat else None

#filtrer les destinations par pays

def filtre_dest(pays):
    curseur.execute(
        """
        SELECT id , ville , pays ,description  FROM Destination WHERE pays = ?
        """,(pays,)

    )
    result = curseur.fetchall()
    return result if result else None


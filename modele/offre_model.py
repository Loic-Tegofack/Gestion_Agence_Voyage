from Databases import shema_sql

con = shema_sql.connexion("test")
curseur = con.cursor()

def ajouter_offre(nom,prix,depart,retour,ville,matricule):

    curseur.execute(
        """
        SELECT id FROM Destination WHERE ville = ?
        """,(ville,)
    )
    id_desti = curseur.fetchone()

    curseur.execute(
        """
        SELECT id FROM Transport WHERE matricule = ?
        """,(matricule,)
    )
    id_transp = curseur.fetchone()

    curseur.execute(
        """
        INSERT INTO Offre (nom,prix, date_depart,date_retour, id_destination,id_transport) VALUES (?,?,?,?,?,?)
        """,(nom,prix,depart,retour,id_desti[0],id_transp[0])
    )
    con.commit()

def supprimer_offre(nom):
    id = id_offre(nom)
    curseur.execute(
        """
        DELETE FROM Offre WHERE id = ?
        """,(id,)
    )
    con.commit()

def id_offre(nom) :
    curseur.execute(
        """
        SELECT id FROM Offre WHERE nom = ?
        """,(nom,)
    )
    id = curseur.fetchone()
    return id[0]

def afficher_offre():
    curseur.execute(
        """
        SELECT o.id, o.nom , o.prix , o.date_depart , o.date_retour , d.ville ,d.pays ,t.type , t.prix ,t.matricule
        FROM Offre as o 
        INNER JOIN Destination as d ON d.id = o.id_destination
        INNER JOIN Transport as t ON t.id = o.id_transport

        """
    )
    affiche = curseur.fetchall()
    return affiche

def rechercher_offre(nom):
    id = id_offre(nom)
    curseur.execute(
        """
        SELECT o.id,o.nom , o.prix , o.date_depart , o.date_retour , d.ville ,d.pays ,t.type , t.prix FROM Offre as o 
        INNER JOIN Destination as d ON d.id = o.id_destination
        INNER JOIN Transport as t ON t.id = o.id_transport
        WHERE o.id = ?
        """,(id,)
    )
    result = curseur.fetchone()
    return result

def modifier_offre(disco,nom):
    id = id_offre(nom)
    for champ , valeur in disco.items() :
        curseur.execute(
        f"""
        UPDATE Offre SET {champ} = ? WHERE id = ?
        """,(valeur,id)
    )
    con.commit()

def offre_existe_deja(nom):
    curseur.execute(
        """
        SELECT 1 FROM Offre WHERE nom = ?
        """,(nom,)
    )
    resultat = curseur.fetchone()
    return resultat[0] if resultat else None

#filtre les offres par prix , date_depart et destination
def filtre_offres(disco):
   conditions = []
   Valeur = []

   prix = disco.get("prix") #.get renvoie None si la cle n'existe pas alors que disco[champ] leve une KeyError si valeur n'existe pas
   depart = disco.get("date_depart")
   destination = disco.get("destination")

   if prix:
        conditions.append("o.prix = ?")
        Valeur.append(prix)
    
   if depart:
        conditions.append("o.date_depart = ?")
        Valeur.append(depart)
    
   if destination: 
        conditions.append("o.id_destination = ?")
        curseur.execute(
        """
        SELECT id FROM Destination WHERE ville = ?
        """,(destination,)
        )
        id_desti = curseur.fetchone()
        Valeur.append(id_desti[0]) 

   requete = f" AND ".join(conditions)

   curseur.execute(
        f"""
        SELECT o.id, o.nom , o.prix , o.date_depart , o.date_retour , d.ville ,d.pays ,t.type , t.prix 
        FROM Offre as o 
        INNER JOIN Destination as d ON d.id = o.id_destination
        INNER JOIN Transport as t ON t.id = o.id_transport
        WHERE {requete}

        """,(tuple(Valeur))
    )
   resultat = curseur.fetchall()
   return resultat
   
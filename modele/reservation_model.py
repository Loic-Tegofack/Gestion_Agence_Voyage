from Databases.db import get_connexion
from datetime import date,datetime

con = get_connexion()
curseur = con.cursor()

def ajouter_resevation(nom_offre,mail_client):
    curseur.execute(
        """
        SELECT u.id FROM Utilisateur as u
        WHERE u.role ='client' AND u.mail = ?
        """,(mail_client,)
    )
    id_client = curseur.fetchone()

    curseur.execute(
        """
        SELECT id FROM Offre 
        WHERE nom = ?
        """,(nom_offre,)
    )
    id_offre = curseur.fetchone()

    dates = date.today()

    curseur.execute(
        """
        INSERT INTO Reservation (date_resevation,status,id_offre,id_client) VALUES (?,'en attente',?,?)
        """,(dates,id_offre[0],id_client[0])
    )
    con.commit()

def supprimer_reservation(mail_client,nom_offre):
    id = id_reservation(mail_client,nom_offre)
    curseur.execute(
        """
        DELETE FROM Reservation WHERE id = ?
        """,(id,)

    )
    con.commit()

def id_reservation(mail_client,nom_offre) :
    curseur.execute(
        """
        SELECT r.id FROM Reservation as r
        INNER JOIN Utilisateur as u ON u.id = r.id_client
        INNER JOIN Offre as o ON r.id_offre = o.id
        WHERE u.role = 'client' AND u.mail = ?  AND o.nom = ?
        ORDER BY r.id DESC
        """,(mail_client,nom_offre)

    )
    id = curseur.fetchone()
    return id[0] if id else None

def afficher_reservation():
    curseur.execute(
        """
        SELECT r.id, o.nom , o.prix , o.date_depart , o.date_retour , r.date_resevation ,r.status ,u.nom , u.prenom , u.tel,u.mail
        FROM  Reservation as r
        INNER JOIN Offre as o ON r.id_offre = o.id
        INNER JOIN Utilisateur as u ON u.id = r.id_client
        WHERE u.role = 'client'

        """

    )
    affiche = curseur.fetchall()
    return affiche

def rechercher_reservation(mail_client,nom_offre):
    id = id_reservation(mail_client,nom_offre)
    curseur.execute(
        """
        SELECT r.id, o.nom , o.prix , o.date_depart , o.date_retour , r.date_resevation ,r.status ,u.nom , u.prenom , u.mail
        FROM  Reservation as r
        INNER JOIN Offre as o ON r.id_offre = o.id
        INNER JOIN Utilisateur as u ON u.id = r.id_client
        WHERE u.role = 'client'  AND r.id = ?

        """,(id,)
    )
    result = curseur.fetchone()
    return result

def filter_Reservation(nom_offre):
    curseur.execute(
        """
        SELECT r.id, o.nom , o.prix , o.date_depart , o.date_retour , r.date_resevation ,r.status ,u.nom , u.prenom , u.mail
        FROM  Reservation as r
        INNER JOIN Offre as o ON r.id_offre = o.id
        INNER JOIN Utilisateur as u ON u.id = r.id_client
        WHERE u.role = 'client'  AND  o.nom = ?

        """,(nom_offre,)
    )
    result = curseur.fetchall()
    return result


def modifier_reservation(disco,mail_client,nom_offre):
    id = id_reservation(mail_client,nom_offre)
    for champ , valeur in disco.items() :
        curseur.execute(
        f"""
        UPDATE Reservation SET {champ}= ?  WHERE id = ?
        """,(valeur,id)

    )
    con.commit()

def reservation_client(mail_client):
    curseur.execute(
        """
        SELECT r.id, o.nom , o.prix , o.date_depart , o.date_retour , r.date_resevation ,r.status ,u.nom , u.prenom , u.tel,u.mail
        FROM  Reservation as r
        INNER JOIN Offre as o ON r.id_offre = o.id
        INNER JOIN Utilisateur as u ON u.id = r.id_client
        WHERE u.role = 'client'  AND  u.mail= ?

        """,(mail_client,)
    )
    result = curseur.fetchall()
    return result

def reservation_deja_existante(mail,offre):
    curseur.execute(
        """
        SELECT 1 FROM  Reservation as r
        INNER JOIN Offre as o ON r.id_offre = o.id
        INNER JOIN Utilisateur as u ON u.id = r.id_client
        WHERE u.role = 'client' AND u.mail= ? AND o.nom = ? AND r.status != 'annuler'

        """,(mail,offre)
    )
    result = curseur.fetchone()
    return result if result else None


def historique_reservation(mail_client):
    curseur.execute(
        """
        SELECT r.id, o.nom , o.prix , o.date_depart , o.date_retour , r.date_resevation ,r.status ,u.nom , u.prenom , u.tel,u.mail
        FROM  Reservation as r
        INNER JOIN Offre as o ON r.id_offre = o.id
        INNER JOIN Utilisateur as u ON u.id = r.id_client
        WHERE u.role = 'client'  AND  u.mail= ? AND r.status NOT IN ('annuler','en attente') and o.date_retour < date('now')

        """,(mail_client,)
    )
    result = curseur.fetchall()
    return result if result else None

def historiques_clients():
    curseur.execute(
        """
        SELECT r.id, o.nom , o.prix , o.date_depart , o.date_retour , r.date_resevation ,r.status ,u.nom , u.prenom , u.tel,u.mail
        FROM  Reservation as r
        INNER JOIN Offre as o ON r.id_offre = o.id
        INNER JOIN Utilisateur as u ON u.id = r.id_client
        WHERE u.role = 'client' AND r.status!= 'en attente' AND o.date_retour < date('now')

        """,
    )
    result = curseur.fetchall()
    return result if result else None




     

import sqlite3

def connexion(bd):
    con = sqlite3.connect(f"Databases/{bd}.db")
    cursor = con.cursor()
    con.execute("PRAGMA foreign_keys = ON")  #active les cles etrangere dans la bd car desactiver par defaut
                 #creation de la table auteur

#Table utilisateurs
    cursor.execute(
        """ CREATE TABLE IF NOT EXISTS Utilisateur (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            nom TEXT  NOT NULL,
            prenom TEXT ,
            mail TEXT NOT NULL UNIQUE ,
            tel INTEGER,
            mdp TEXT NOT NULL,
            role TEXT CHECK (role IN ('client','personnel'))
        )
        """
    )
#Table Destinations
    cursor.execute(
        """CREATE TABLE IF NOT EXISTS Destination(
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            ville TEXT NOT NULL,
            pays TEXT NOT NULL,
            description TEXT
        )
        """
    )
#Table Transports
    cursor.execute(
        """CREATE TABLE IF NOT EXISTS Transport(
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            type TEXT NOT NULL,
            capacite INTEGER NOT NULL,
            prix REAL NOT NULL,
            matricule TEXT NOT NULL UNIQUE
        )

        """
    )
#Table Offres
    cursor.execute(
        """CREATE TABLE IF NOT EXISTS Offre(
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            nom TEXT NOT NULL UNIQUE,
            prix REAL NOT NULL ,
            date_depart TEXT NOT NULL,
            date_retour TEXT NOT NULL,
            id_destination INTEGER,
            id_transport INTEGER,

            FOREIGN KEY(id_destination) REFERENCES Destination(id),
            FOREIGN KEY(id_transport) REFERENCES Transport(id)
        )
        """
    )
#Table Reservations
    cursor.execute(
        """CREATE TABLE IF NOT EXISTS Reservation(
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            date_resevation TEXT NOT NULL,
            status TEXT NOT NULL CHECK (status IN ('en attente','confirme','annuler')) ,
            id_offre INTEGER NOT NULL,
            id_client INTEGER NOT NULL,

            FOREIGN KEY(id_client) REFERENCES Utilisateur(id),
            FOREIGN KEY(id_offre) REFERENCES Offre(id)
        )
        """
    )

    con.commit()
    
    return con
connexion("test")
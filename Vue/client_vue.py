import FreeSimpleGUI as sg
import sys,os

sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__),'..')))
from Controleur import Session
from Vue import offre_vue,reservation_vue,connexion_vue

com = connexion_vue.con

def client(infos_client):
    mail = infos_client['mail']
    role = infos_client['role']
    nom = infos_client['nom']
    prenom = infos_client['prenom']


    if role != 'client':
        sg.popup("Vous ne pouvez acceder a cette interface , Merci de vous creer un compte!")
        return
    
    offre_vue.offres_vue(role,infos_client)

    layout = [
        [sg.Button("Catalogue_Ofrres",button_color='blue',key='offres')],
        [sg.Button("Mes Reservations",button_color='green',key='reserv')],
        [sg.Button("Historique_Reservation",key='historique')],
        [sg.Button("Me Deconnecter",button_color='red',key='quitter')]
    ]

    window = sg.Window(f"Bienvenue {nom} {prenom}",layout,resizable=True)
    while True:
        event ,values = window.read()

        if event in (sg.WIN_CLOSED ,'quitter' ):
            com.deconnexion()
            window.close()
            break

        if event == 'offres':
            window.hide()
            offre_vue.offres_vue(role,infos_client)
            window.un_hide()
        if event == 'reserv':
            window.hide()
            reservation_vue.mes_reservations(role,mail)
            window.un_hide()

infos_client={
    "nom": "tegofack",
    "prenom" : "loic",
    "mail":"loictegofack@gmail.com",
    "role":"client"
}

client(infos_client)
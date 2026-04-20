import FreeSimpleGUI as sg

import os ,sys

sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__),'..')))
from Controleur import reservation_controleur

def afficher_resev(role):

    if role == 'client':
        sg.popup("Vous n'avez pas le niveau requis pour executer cette action")
        return
    
    reservations = reservation_controleur.afficher_reserv()
    resev = []

    for booking in reservations:
        frame = [booking['offre'],booking['prix'] ,booking['depart'],booking['retour'],booking['date_reservation'],booking['status'],
            booking['nom_client'],booking['prenom'],booking['tel'],booking['mail']
            
        ]
        resev.append(frame)
    layout = [ [sg.Table(values=resev,headings=["Offre","Prix_Offre","Depart","Retour","Reserver le","Status de la Reservation"
                                                ,"Nom_Client","Prenom","Contact","Mail"],
                justification='center',num_rows=5, expand_x=True,alternating_row_color='lightblue',
                auto_size_columns=False,col_widths=[15]*10,key='tableau',enable_events=True)
        ]]
    
    window = sg.Window("Reservations",layout)

    while True:
        event , values = window.read()

        if event == sg.WIN_CLOSED :
            window.close()
            break

        if event == 'tableau':
            ligne_selectionnee = values['tableau']
            if ligne_selectionnee:

                index = ligne_selectionnee[0]
                reservation =  resev[index]
            
                choix = sg.popup_menu(["Supprimer","Modifier","Annuler"])
                if choix == "Supprimer":
                    if supprimer_reservation(reservation[9],role,reservation[0]):
                        window.close()
                        afficher_resev(role)
                        break
                elif choix == "Modifier":
                    if modifier_resev(role,reservation):
                        window.close()
                        afficher_resev(role)
                        break
                elif choix =='Annuler':
                    if annuler_reservation(role,reservation[9],reservation[0]):
                        window.close()
                        afficher_resev(role)
                        break
                else:
                    continue
    window.close()


def supprimer_reservation(mail,role,offre):

    reponse = sg.popup_yes_no("Souhaitez-vous supprimer cette reservation ?\nCette action est irreversible")
    if reponse == 'Yes':
        try:
            reservation_controleur.supprimer_reserv(role,mail,offre)
            sg.popup("Réservation supprimée")
            return True
        except Exception as e :
            sg.popup_error(str(e))
    
    else:
        return False

def modifier_resev(role,resev):
    layout = [
        [sg.Text("Offre :"),sg.Input(resev[0],key='offre')],
        [sg.Text("Status :"),sg.Input(resev[5],key='status')],
        [sg.Text("Mail:"),sg.Input(resev[9],key='mail')],
        [sg.Button("Modifier",button_color='blue',key='update')]

    ]

    window = sg.Window("Modification",layout)

    dic_anciene_valeur = {
            "offre":resev[0],
            "status":resev[5],
            "mail":resev[9]  
        }

    while True:
        event,values = window.read()

        if event == sg.WIN_CLOSED:
            window.close()
            break
        if event == 'update':

            dict_nouvelle_valeur = {
            "offre":values['offre'],
            "status":values['status'],
            "mail":values['mail'] 
             }
            
            if  dict_nouvelle_valeur !=dic_anciene_valeur:
                try:
                    reservation_controleur.modifier_reserv(role,dic_anciene_valeur['mail'],dic_anciene_valeur['offre'],
                                                           dic_anciene_valeur['status'],dict_nouvelle_valeur['status'],
                                                           dict_nouvelle_valeur['mail'],dict_nouvelle_valeur['offre'])
                    sg.popup("Reservation Modifier avec succes !")
                    window.close()
                    return True
                
                except Exception as e :
                    sg.popup_error(str(e))
            
            else :
                sg.popup("Aucune modification apporte !")
                return False
    


def annuler_reservation(role,mail,offre):
    
    try:
        reponse = sg.popup_yes_no("Souhaitez-vous annuler cette reservation ?")
        if reponse == 'Yes':
            reservation_controleur.annuler_reservation(role,mail,offre)
            sg.popup("Reservation Annule !")
            return True
        else:
            return False
    
    except Exception as e:
        sg.popup(str(e))

def mes_reservations(role,mail):
    
    if role != 'client':
        sg.popup("Vous n'avez pas le niveau requis pour executer cette action")
        return
    
    reservations = reservation_controleur.reservations_client(mail)
    book = []

    if not reservations:
        sg.popup("Vous n'avez aucune reservation en cours (ou en attente) pour le moment !")
        return

    for reservation in reservations:
        if reservation['status'] != 'annuler':
            frame = [
                [sg.Text("Offre :"),sg.Input(reservation['offre'],readonly=True)],
                [sg.Text("Prix :"),sg.Input(reservation['prix'],readonly=True)],
                [sg.Text("Depart:"),sg.Input(reservation['depart'],readonly=True),sg.Text("Retour :"),sg.Input(reservation['retour'],readonly=True)],
                [sg.Text("Reserver Le :"),sg.Input(reservation['date_reservation'],readonly=True)],
                [sg.Text("Status :"),sg.Input(reservation['status'],readonly=True)],
                [sg.Button("Annuler",button_color='red',key=f'disc_{reservation["id"]}')]
            ]
            book.append([sg.Frame(f"Reservation_{reservation['id']}",frame)])
    
    if not book:
        sg.popup("Vous n'avez aucune reservation en cours (ou en attente) pour le moment !")
        return
    
    layout = book
    window = sg.Window("Mes Reservations",layout)

    while True:
        event ,values = window.read()

        if event == sg.WIN_CLOSED:
            window.close()
            break

        if event.startswith('disc'):
            event_reservation = event.replace('disc_','')
            for resev in reservations:
                if event_reservation == str(resev['id']):
                    if annuler_reservation(role,resev['mail'],resev['offre']) :
                        window[f'disc_{event_reservation}'].update(visible = False)

    window.close()
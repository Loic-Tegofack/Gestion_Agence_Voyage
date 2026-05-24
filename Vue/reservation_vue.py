import FreeSimpleGUI as sg
from datetime import datetime,date

import os ,sys

sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__),'..')))
from Controleur import reservation_controleur


def supprimer_reservation(mail,role,offre):

    try:
            reservation_controleur.supprimer_reserv(role,mail,offre)
            return True
    except Exception as e :
            sg.popup_error(str(e))
            return False
    


def modifier_resev(role,resev):
    layout = [
        [sg.Text("Offre :",size=(10,1), font=("Helvetica",11,"bold"), pad=(0,10)),sg.Input(resev[0],key='offre')],
        [sg.Text("Status :",size=(10,1), font=("Helvetica",11,"bold"), pad=(0,10)),sg.Combo(values=('en attente','confirme','annuler'),readonly=True,default_value=resev[5],key='status')],
        [sg.Text("Mail:",size=(10,1), font=("Helvetica",11,"bold"), pad=(0,10)),sg.Input(resev[9],key='mail')],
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
            
#on compare les anciennes et les nouvelles valeurs pour detecter si modification a eu lieu ou non            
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
            
    window.close()

#cette fonction met a jours le status d'une reservation par Annuler dans la table reservation , mais ne la supprime pas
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


#Fonction affichant l'integralite des reservations effectuees par les clients de l'agence ,//accessible uniquement par le personnel de l'agence!
def afficher_resev(role):

    if role == 'client':
        sg.popup("Vous n'avez pas le niveau requis pour executer cette action")
    
    reservations = reservation_controleur.afficher_reserv()
    if not reservations:
        return [[sg.Text("Aucune Reservation n'a encore ete faite pour le moment !")]],[]
    resev = []

    for booking in reservations:
        resev.append([booking['offre'],booking['prix'] ,booking['depart'],booking['retour'],booking['date_reservation'],booking['status'],
            booking['nom_client'],booking['prenom'],booking['tel'],booking['mail']])

    layout = [ [sg.Table(values=resev,headings=("Offre","Prix_Offre","Depart","Retour","Reserver le","Status de la Reservation",
                                                "Nom_Client","Prenom","Contact","Mail"),
                justification='center',expand_x=True,alternating_row_color='lightblue',auto_size_columns=False,
                col_widths=[15]*10,key='tab',enable_events=True,select_mode= sg.TABLE_SELECT_MODE_EXTENDED,
                #l'attribut select mode , permet de selectionner plusieur le tableau, et prend pour valeur:
                #TABLE_SELECT_MODE_NONE OU ..._EXTENDED OU BROWSE,ici on choisir EXTENDED pour permettre une selection multiple
                right_click_menu=['$Menu',["Supprimer","Modifier","Annuler"]])],#le symbole $ cree un raccourci qui
                                                                                # permet d'ouvrir le menu lorsqu'on clique sur la lettre M

                [sg.Button("Supprimer Reservation(s)",button_color='red',key='delete_resev')]
            ]
    
    return layout,resev


#Fonction affichant les reservations d'un client,accessible uniquement par le client
def mes_reservations(role,mail):
    
    if role != 'client':
        sg.popup("Vous n'avez pas le niveau requis pour executer cette action")
        return
    
    reservations = reservation_controleur.reservations_client(mail)
    book = []

    if not reservations:
        return [[sg.Text("Vous n'avez aucune reservation en cours (ou en attente) pour le moment !",font=("Any", 12), text_color='yellow')]]

    for reservation in reservations:
        date_retour = reservation['retour']
        retour = datetime.strptime(date_retour,"%Y-%m-%d").date() #on convertir la variable "date_retour"(de type string) en object Date pour effectuer la comparaison
        #car une reservation ne peut etre afficher que si son status est different de 'Annuler' et la date de retour est > a la date du jours actuelle
        if reservation['status'] != 'annuler' and retour >= date.today():
            frame = [
                [sg.Text("Offre :",size=(10,1), font=("Helvetica",11,"bold"), pad=(0,10)),sg.Input(reservation['offre'],readonly=True)],
                [sg.Text("Prix :",size=(10,1), font=("Helvetica",11,"bold"), pad=(0,10)),sg.Input(f"{reservation['prix']}€ ",readonly=True)],
                [sg.Text("Depart:",size=(10,1), font=("Helvetica",11,"bold"), pad=(0,10)),sg.Input(reservation['depart'],readonly=True),
                sg.Text("Retour :",size=(10,1), font=("Helvetica",11,"bold"), pad=(0,10)),sg.Input(reservation['retour'],readonly=True)],
                [sg.Text("Reserver Le :",size=(10,1), font=("Helvetica",11,"bold"), pad=(0,10)),sg.Input(reservation['date_reservation'],readonly=True)],
                [sg.Text("Status :",size=(10,1), font=("Helvetica",11,"bold"), pad=(0,10)),sg.Input(reservation['status'],readonly=True)],
            ]
        #quand le status d'une reservation passe a "Confirmee",le client ne peut plus annuler celle-ci
            if reservation['status'] != 'confirme':
                frame.append([sg.Button("Annuler",button_color='red',key=f'disc_{reservation["id"]}',size=(15,1), pad=(30,12))])
            resev_id = reservation['id']
            book.append([sg.Frame(f"{reservation['offre']}",frame,key=f'Reservation_{resev_id}')])
            
    
    if not book:
        return [[sg.Text("Vous n'avez aucune reservation en cours (ou en attente) pour le moment !",font=("Any", 12), text_color='yellow')]]
    
    layout = book


    return layout

#Une reservation est enregistree comme historique si: la reservation a ete confirmer par le personnel et la date de retour <  la date du jours
def historique(mail,role):
    if role != 'client':
        sg.popup("Vous n'avez pas le niveau requis pour executer cette action")
        return
    
    hist = reservation_controleur.historiques_resevation(mail)
    if not hist:
        return [[sg.Text("Aucun Historique pour le moment!",font=("Any", 12), text_color='yellow')]]

    book = []
    for history in hist:
       
        frame = [
                [sg.Text("Offre :",size=(10,1), font=("Helvetica",11,"bold"), pad=(0,10)),sg.Input(history['offre'],readonly=True)],
                [sg.Text("Prix :",size=(10,1), font=("Helvetica",11,"bold"), pad=(0,10)),sg.Input(f"{history['prix']} € " ,readonly=True)],
                [sg.Text("Depart:",size=(10,1), font=("Helvetica",11,"bold"), pad=(0,10)),sg.Input(history['depart'],readonly=True),
                 sg.Text("Retour :"),sg.Input(history['retour'],readonly=True)],
                [sg.Text("Reserver Le :",size=(10,1), font=("Helvetica",11,"bold"), pad=(0,10)),sg.Input(history['date_reservation'],readonly=True)],
                [sg.Text("Status :",size=(10,1), font=("Helvetica",11,"bold"), pad=(0,10)),sg.Input(history['status'],readonly=True)]
            ]
        hist_id = history['id']
        book.append([sg.Frame(f"history_{history['offre']}",frame,key=f'history_{hist_id}')])
    
            
    layout = book

    return layout #retourne une liste contenant l'historique des reservations

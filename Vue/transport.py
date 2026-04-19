import FreeSimpleGUI as sg
import os ,sys


sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__),'..')))
from Controleur import transport_controleur

def ajouter_transport(role):
    layout = [
        [sg.Text("Les champs marque d'un * sont obligatoire !",text_color='blue')],
        [sg.HorizontalSeparator(pad=(0,15))],

        [sg.Text("Type de Transport* :"),sg.Input(key='type')],
        [sg.Text("Capcite* :"),sg.Input(key='capacite')],
        [sg.Text("Prix d'un voyage* :"),sg.Input(key='prix')],
        [sg.Text("Matricule*"),sg.Input(key='mat')],

        [sg.HorizontalSeparator(pad=(0,15))],
        [sg.Button("Ajouter",button_color='green',key='add'),sg.Button("Retour",button_color='black',key='annuler')]
    ]

    window = sg.Window("Ajouter_Moyen_Transport",layout)

    while True:
        event,values = window.read()

        if event == 'annuler' or event == sg.WIN_CLOSED:
            window.close()
            break

        if event == 'add':
            type = values['type']
            capacite = values['capacite']
            prix = values['prix']
            mat = values['mat']
            try:
                transport_controleur.enregistrer_transp(role,type,capacite,prix,mat)
                sg.popup("Moyen de transport Ajoute avec succes !")
                window['type'].update('')
                window['prix'].update('')
                window['mat'].update('')
                window['capacite'].update('')
            except Exception as e :
                sg.popup_error(str(e))
               
    window.close()


def supprimer_transport(role,mat):
    try:
        reponse = sg.popup_yes_no("Souhaitez-vous supprimer ce moyen de transport ? \n" "Attention, cette Action es irreversible !")
        if reponse == 'Yes' :
            transport_controleur.supprimer_transp(role,mat)
            sg.popup(f"Le transport {mat} a ete supprimer avec succes !")
            return True
        else:
            return
    except Exception as e :
        sg.popup_error(str(e))


def modifier_transport(role,transport):
    layout = [
        [sg.Text("Type de Transport* :"),sg.Input(transport['type'],key='type')],
        [sg.Text("Capcite* :"),sg.Input(transport['capacite'],key='capacite')],
        [sg.Text("Prix d'un voyage* :"),sg.Input(transport['prix'],key='prix')],
        [sg.Text("Matricule*"),sg.Input(transport['matricule'],key='mat')],

        [sg.HorizontalSeparator(pad=(0,15))],
        [sg.Button("Modifier",button_color='blue',key='update'),sg.Button("Retour",button_color='green',key='annuler')]
    ]

    window = sg.Window("Modifier_Moyen_Transport",layout)

    while True:
        event,values = window.read()

        if event == 'annuler' or event == sg.WIN_CLOSED:
            window.close()
            break
        
        if event=='update':
            type = values['type']
            capacite = values['capacite']
            prix = values['prix']
            mat= values['mat']

            ancien_type = transport['type']
            ancien_capacite = transport['capacite']
            ancien_prix = transport['prix']
            ancien_mat = transport['matricule']

            if type != ancien_type or prix != ancien_prix or capacite != ancien_capacite or mat != ancien_mat:
                try:
                    transport_controleur.modifier_transp(role,type,capacite,prix,ancien_mat,mat)
                    sg.popup(f"Le moyen de transpot {ancien_mat} a bien ete modifie !")
                    window.close()

                except Exception as e :
                    sg.popup_error(str(e))
            
            else :
                sg.popup("Aucune modification n'a ete apporte !")
                
    
    window.close()

def transp_vue(role):
    tout_transport = transport_controleur.afficher_transp(role)
    transports = []

    if not tout_transport:
        sg.popup("Aucun moyen de transport n'a encore ete enregistre")
        return

    for transps in tout_transport:
        frame = [
            [sg.Text(f"Type : {transps['type']}")],
            [sg.Text(f"Capacite :{transps['capacite']} ")],
            [sg.Text(f"Prix : {transps['prix']}")],
            [sg.Text(f"Matricule : {transps['matricule']}")],
            [sg.Button("Modifier",button_color='blue',key=f"modif_{transps['matricule']}"),
            sg.Button("Supprimer",button_color='red',key=f"supp_{transps['matricule']}")]
        ]
        transports.append([sg.Frame(f"Transport__{transps['matricule']}",frame)])
    
    layout = transports
    window = sg.Window("Moyen de Transports",layout)

    while True:
        event,values = window.read()

        if event == sg.WIN_CLOSED:
            window.close()
            break

        if event.startswith('modif'):
            event_mat = event.replace('modif_','')
            for transps in tout_transport:
                if event_mat == transps['matricule']:
                    modifier_transport(role,transps)
            window.close()
            transp_vue(role)
            break
        
        if event.startswith('supp'):
            event_mat = event.replace('supp_','')
            if supprimer_transport(role,event_mat) :
                transp_vue(role)
                break
            else:
                continue
    
    window.close()


    
            

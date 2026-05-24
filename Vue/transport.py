import FreeSimpleGUI as sg
import os ,sys


sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__),'..')))
from Controleur import transport_controleur

def valeurs_chargees_en_bd(role):

    transports = transport_controleur.afficher_transp(role)
    
    return transports #retourne la liste des transports enregistrer dans la BD
    

def ajouter_transport(role):
    
    layout = [
        [sg.Text("Les champs marque d'un * sont obligatoire !",text_color='blue',size=(18,1), font=("Helvetica",11,"bold"), pad=(0,10))],
        [sg.HorizontalSeparator(pad=(0,15))],

        [sg.Text("Type de Transport* :",size=(18,1), font=("Helvetica",11,"bold"), pad=(0,10)),sg.Input(key='type')],
        [sg.Text("Capacite* :",size=(18,1), font=("Helvetica",11,"bold"), pad=(0,10)),sg.Input(key='capacite')],
        [sg.Text("Prix d'un voyage* :",size=(18,1), font=("Helvetica",11,"bold"), pad=(0,10)),sg.Input(key='prix')],
        [sg.Text("Matricule*",size=(18,1), font=("Helvetica",11,"bold"), pad=(0,10)),sg.Input(key='mat')],

        [sg.HorizontalSeparator(pad=(0,15))],
        [sg.Button("Ajouter",button_color='green',key='add',size=(15,1), pad=(30,12)),
        sg.Button("Retour",button_color='black',key='annuler',size=(15,1), pad=(30,12))]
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

                window.close()
                return True
            
            except Exception as e :
                sg.popup_error(str(e))
                return
               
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
    transports = valeurs_chargees_en_bd(role) 

    matr = []
    type_ = []

    for transp in transports:
        matr.append(transp['matricule'])
        type_.append(transp['type'])

    matricule = sorted(list(set(matr))) #la fonction sorted permet de classer par ordre alphabetique les occurences d'une liste
    matricule.insert(0,"-- Choisir un matricule --")
    type_transp = sorted(list(set(type_))) #la fonction set permet de supprimer les doublons d'une liste et list transformer en liste
    type_transp.insert(0, "-- Choisir un type --")

    
    layout = [
        [sg.Text("Type de Transport* :",size=(18,1), font=("Helvetica",11,"bold"), pad=(0,10)),
        sg.Combo(values=type_transp,enable_events=True,readonly=True,default_value=transport['type'],key='type')],
        [sg.Text("Capacite* :",size=(18,1), font=("Helvetica",11,"bold"), pad=(0,10)),sg.Input(transport['capacite'],key='capacite')],
        [sg.Text("Prix d'un voyage* :",size=(18,1), font=("Helvetica",11,"bold"), pad=(0,10)),sg.Input(transport['prix'],key='prix')],
        [sg.Text("Matricule*",size=(18,1), font=("Helvetica",11,"bold"), pad=(0,10)),
        sg.Combo(values=matricule,enable_events=True,readonly=True,default_value=transport['matricule'],key='mat')],

        [sg.HorizontalSeparator(pad=(0,15))],
        [sg.Button("Modifier",button_color='blue',key='update',size=(15,1), pad=(30,12)),
        sg.Button("Retour",button_color='green',key='annuler',size=(15,1), pad=(30,12))]
    ]

    window = sg.Window("Modifier_Moyen_Transport",layout)

    ancienne_valeur = {
        "type": str(transport['type']),
        "capacite":int(transport['capacite']),
        "prix":float(transport['prix']),
        "matricule": str(transport['matricule'])
    }

    while True:
        event,values = window.read()
        
        if event == 'annuler' or event == sg.WIN_CLOSED:
            window.close()
            break

        if event == 'type':
            type_choisie = values['type']
            mat_correspondant = []

            if type_choisie == "-- Choisir un type --":
                window['mat'].update(values=matricule,value=(''))
            else:
                for trans in transports :
                    if trans['type'] == type_choisie:
                                mat_correspondant.append(trans['matricule'])
                        
                window['mat'].update(values=mat_correspondant,value=('')) #values=(''),reanitialise la selection actuelle !
        
        if event == 'mat':
            mat_choisie = values['mat']
            type_correspondant = []
            
            if mat_choisie == "-- Choisir un matricule --":
                    window['type'].update(values=type_transp)
            else:
                for locomotion in transports:
                
                    if locomotion['matricule'] == mat_choisie:
                            type_correspondant.append(locomotion['type'])
                            window['type'].update(value=type_correspondant)
                            break
        
        if event=='update':
            try:
                prix = float(values['prix'].strip().replace(',','.'))
                capaciter = int(values['capacite'])

                nouvelle_valeurs = {
                    "type":values['type'],
                    "capacite":capaciter,
                    "prix":prix,
                    "matricule":values['mat']
                }

                if nouvelle_valeurs == ancienne_valeur:
                     sg.popup("Aucune modification n'a ete apporte !")
                     continue # On attend le prochain événement

                transport_controleur.modifier_transp(role,nouvelle_valeurs['type'],nouvelle_valeurs['capacite'],
                                                        nouvelle_valeurs['prix'],ancienne_valeur['matricule'],nouvelle_valeurs['matricule'])
                sg.popup(f"Le moyen de transpot {ancienne_valeur['matricule']} a bien ete modifie !")
                window.close()
                return True

            except Exception as e :
                    sg.popup_error(str(e))
                    return
    
    window.close()

def transp_vue(role):
    tout_transport = transport_controleur.afficher_transp(role)
    transports = []

    if role == 'personnel':
        transports.append([sg.Button("Ajouter Un Transport",button_color='green',size=(15,1), pad=(35,20),key='add_transp')])

    if not tout_transport:
        return [[sg.Text("Aucun moyen de transport n'a encore ete enregistre")]]

    for transps in tout_transport:
        frame = [
            [sg.Text(f"Type : {transps['type']}",size=(18,1), font=("Helvetica",11,"bold"), pad=(0,10))],
            [sg.Text(f"Capacite :{transps['capacite']} Place",size=(18,1), font=("Helvetica",11,"bold"), pad=(0,10))],
            [sg.Text(f"Prix : {transps['prix']} € ",size=(18,1), font=("Helvetica",11,"bold"), pad=(0,10))],
            [sg.Text(f"Matricule : {transps['matricule']}",size=(18,1), font=("Helvetica",11,"bold"), pad=(0,10))],
            [sg.Button("Modifier",button_color='blue',key=f"modif_{transps['matricule']}",size=(15,1), pad=(30,12)),
            sg.Button("Supprimer",button_color='red',key=f"supp_{transps['matricule']}",size=(15,1), pad=(30,12))]
        ]
        transports.append([sg.Frame(f"Transport__{transps['matricule']}",frame)])
    
    layout = transports

    return layout
  




    
            

import FreeSimpleGUI as sg
import sys,os

sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__),'..')))
from Controleur import destination_controleur

def valeurs_charger_en_bd():
    destinations = destination_controleur.afficher_dest()
    ville = []
    pays = []

    for dest in destinations:
        ville.append(dest['ville'])
        pays.append(dest['pays'])
    
    return ville , pays


def detail_dest(role,dest):
    layout = [
        [sg.Text("Destination",size=(10,1), font=("Helvetica",11,"bold"), pad=(0,10))],
        [sg.HorizontalSeparator(pad=(0,15))],

        [sg.Text("Ville :",size=(10,1), font=("Helvetica",11,"bold"), pad=(0,10)),sg.Input(dest[0],readonly=True)],
        [sg.Text("Pays :",size=(10,1), font=("Helvetica",11,"bold"), pad=(0,10)),sg.Input(dest[1],readonly=True)],
        [sg.HorizontalSeparator(pad=(0,15))],

        [sg.Text("Description :",size=(10,1), font=("Helvetica",11,"bold"), pad=(0,10)),sg.Multiline(dest[2],no_scrollbar=True,disabled=True,border_width=0,size=(40,5))],
        [sg.HorizontalSeparator(pad=(0,15))],

        [sg.Button("Modifier",key='update',button_color='blue',size=(15,1), pad=(30,12)),sg.Button("Supprimer",button_color='red',key='del',size=(15,1), pad=(30,12)),
        sg.Button("Quitter",button_color='green',key='out',size=(15,1), pad=(30,12))]

    ]

    window = sg.Window("Detail_offre",layout)

    while True:
        event,values = window.read()

        if event =='out' or event == sg.WIN_CLOSED:
            window.close()
            break
        if event == 'update':
            window.hide()
            modifier = modifier_dest(role,dest)
            if modifier:
                window.close()
                return True
            window.un_hide()
        if event =='del':
            window.hide()
            if supprimer_dest(role,dest):
                window.close()
                return True
            window.un_hide()
            


def modifier_dest(role,dest):

    city,country = valeurs_charger_en_bd()
       
    layout = [
        [sg.Text("Destination",size=(10,1), font=("Helvetica",11,"bold"), pad=(0,10))],
        [sg.HorizontalSeparator(pad=(0,15))],

        [sg.Text("Ville :",size=(10,1), font=("Helvetica",11,"bold"), pad=(0,10)),sg.Combo(values=city,readonly=True,default_value=dest[0],key='ville')],
        [sg.Text("Pays :",size=(10,1), font=("Helvetica",11,"bold"), pad=(0,10)),sg.Combo(values=country,readonly=True,default_value=dest[1],key='pays')],
        [sg.HorizontalSeparator(pad=(0,15))],

        [sg.Text("Description :",size=(10,1), font=("Helvetica",11,"bold"), pad=(0,10)),sg.Multiline(dest[2],no_scrollbar=True,border_width=0,size=(40,5),key='desc')],
        [sg.HorizontalSeparator(pad=(0,15))],

        [sg.Button("Valider_Modification",key='update',button_color='blue',size=(15,1), pad=(30,12)),sg.Button("Quitter",button_color='green',key='out',size=(15,1), pad=(30,12))]

    ]

    window = sg.Window("Modification_Destination",layout)

    ville_actuelle = dest[0]
    pays_actuelle = dest[1]
    ancien_desc = dest[2]

    while True:
        event,values = window.read()

        if event =='out' or event == sg.WIN_CLOSED:
            window.close()
            break
        if event == 'update':
            ville = values['ville']
            pays = values['pays']
            description = values['desc']
           
            try:
                if ville_actuelle != ville or pays_actuelle != pays or description != ancien_desc :
                     destination_controleur.modifier_dest(role,ville_actuelle,ville,pays_actuelle,pays,description)
                     sg.popup_ok("Modification(s) enregistree(s)")
                     window['ville'].update(ville)
                     window['pays'].update(pays)
                     window['desc'].update(description)
                     window.close()
                     return True
                else :
                    sg.popup("Aucune modification apporter")
            except Exception as e :
                sg.popup_error(str(e))

    window.close()


def supprimer_dest(role,dest):
    try:
        reponse = sg.popup_yes_no("Souhaitez vous supprimer cette destination ?","Attention,cette action est irreversible !")
        if reponse == 'Yes':
             destination_controleur.effacer_destination(role,dest[0])
             sg.popup("Destination supprimer avec succes !")
             return True
        else:
            return False
    
    except Exception as e :
        sg.popup_error(str(e))
        

def ajouter_dest(role_utilisateur):
 
    layout = [
        [sg.Text("Les champs marque d'un * sont obligatoire !",text_color='blue')],
        [sg.HorizontalSeparator(pad=(0,15))],

        [sg.Text("Ville*",size=(10,1), font=("Helvetica",11,"bold"), pad=(0,10)),sg.Input(key='ville')],
        [sg.Text("Pays*",size=(10,1), font=("Helvetica",11,"bold"), pad=(0,10)),sg.Input(key='pays')],

        [sg.HorizontalSeparator(pad=(0,15))],
        [sg.Frame("Detail supplementaire",layout=[[sg.Text("Description",size=(10,1), font=("Helvetica",11,"bold"), pad=(0,10)),sg.Multiline(key='desc')]],title_color='blue')],

        [sg.HorizontalSeparator(pad=(0,15))],
        [sg.Button("Ajouter",button_color='blue',key='add',size=(15,1), pad=(30,12)),
         sg.Button("Retour",button_color='green',key='annuler',size=(15,1), pad=(30,12))]
    ]

    window = sg.Window("Ajouter_Destination",layout)

    while True:
        event,values = window.read()


        if event in (sg.WIN_CLOSED , 'annuler'):
            window.close()
            break

        if event == 'add':
            ville = values['ville']
            pays = values['pays']
            desc = values['desc']
            try:
                destination_controleur.creer_destination(role_utilisateur,ville,pays,desc)
                sg.popup(f"La ville {ville} de {pays} a bien ete enregistrer comme destination !")
                window['ville'].update('')
                window['pays'].update('')
                window['desc'].update('')
                
                return True

            except Exception as e:
                sg.popup_error(str(e))
                return False
    
    window.close()


def dest_vue(role):

    if role != 'personnel':
        sg.popup("Vous n'avez pas les permissions requises pour acceder a cette vue!")
        return

    dest = destination_controleur.afficher_dest()
    lieu = []
    if not dest :
         return [[sg.Text("Aucune destination enregistrer pour le moment")]]

    for destinations in dest:
         lieu.append([destinations['ville'],destinations['pays'],destinations['description']])
                
    layout = [
                [sg.Button("Ajouter Destination",button_color='blue',key='add_dest',size=(15,1), pad=(30,12))]  ,
                [sg.Table(values=lieu,headings=("Ville","Pays","Description"),justification='center'
                ,enable_events=True,vertical_scroll_only=True,key='tableau',
                auto_size_columns=False,col_widths=[25, 25 , 25],
                num_rows=10, expand_x=True,alternating_row_color='lightblue') ]        
        ]

    return layout,lieu

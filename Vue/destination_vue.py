import FreeSimpleGUI as sg
import sys,os

sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__),'..')))
from Controleur import destination_controleur

def dest_vue():

    dest = destination_controleur.afficher_dest()
    lieu = []
    if not dest :
        sg.popup("Aucune destination enregistrer pour le moment")
        return
    for destinations in dest:
         lieu.append([destinations['ville'],destinations['pays'],destinations['description']])
                
    layout = [
         [sg.Table(values=lieu,headings=("Ville","Pays"),justification='center'
                ,enable_events=True,vertical_scroll_only=True,key='tableau',
                auto_size_columns=False,col_widths=[25, 25],
                num_rows=10, expand_x=True,alternating_row_color='lightblue') ]  
        ]

    window = sg.Window("Destination_Voyage",layout,resizable=True)

    while True:
        event , values = window.read()
        if event == sg.WIN_CLOSED:
            break
        if event == 'tableau':
            ligne_selectionnee = values['tableau']
            if ligne_selectionnee:
                index = ligne_selectionnee[0]
                destination = lieu[index]
                window.hide()
                detail = detail_dest("personnel",destination)
                if detail:
                    dest = destination_controleur.afficher_dest()
                    lieu = []
                    for destinations in dest:
                         lieu.append([destinations['ville'],destinations['pays'],destinations['description']])
                    window['tableau'].update(values=lieu)
                
                window.un_hide()
                
    window.close()


def detail_dest(role,dest):
    if role == 'client' or role is None :
        sg.popup_error("Vous n'avez pas le niveau requis pour executer cette action")
        return
    layout = [
        [sg.Text("Destination")],
        [sg.HorizontalSeparator(pad=(0,15))],

        [sg.Text("Ville :"),sg.Input(dest[0],readonly=True)],
        [sg.Text("Pays :"),sg.Input(dest[1],readonly=True)],
        [sg.HorizontalSeparator(pad=(0,15))],

        [sg.Text("Description :"),sg.Multiline(dest[2],no_scrollbar=True,disabled=True,border_width=0,size=(40,5))],
        [sg.HorizontalSeparator(pad=(0,15))],

        [sg.Button("Modifier",button_color='blue',key='update'),sg.Button("Supprimer",button_color='red',key='del'),
        sg.Button("Quitter",button_color='green',key='out')]

    ]

    window = sg.Window("Detail_offre",layout)

    while True:
        event,values = window.read()

        if event =='out' or event == sg.WIN_CLOSED:
            window.close()
            break
        if event == 'update':
            window.hide()
            modifier = modifier_dest("personnel",dest)
            if modifier:
                window.close()
                return True
            window.un_hide()
        if event =='del':
            window.hide()
            supprimer = supprimer_dest("personnel",dest)
            if  supprimer:
                window.close()
                return True
            window.close()
            break


def modifier_dest(role,dest):
       
    layout = [
        [sg.Text("Destination")],
        [sg.HorizontalSeparator(pad=(0,15))],

        [sg.Text("Ville :"),sg.Input(dest[0],key='ville')],
        [sg.Text("Pays :"),sg.Input(dest[1],key='pays')],
        [sg.HorizontalSeparator(pad=(0,15))],

        [sg.Text("Description :"),sg.Multiline(dest[2],no_scrollbar=True,border_width=0,size=(40,5),key='desc')],
        [sg.HorizontalSeparator(pad=(0,15))],

        [sg.Button("Valider_Modification",button_color='blue',key='update'),sg.Button("Quitter",button_color='green',key='out')]

    ]

    window = sg.Window("Modification_Destination",layout)

    while True:
        event,values = window.read()

        if event =='out' or event == sg.WIN_CLOSED:
            window.close()
            break
        if event == 'update':
            ville_actuelle = dest[0]
            pays_actuelle = dest[1]
            ville = values['ville']
            pays = values['pays']
            description = values['desc']

            try:
                destination_controleur.modifier_dest(role,ville_actuelle,ville,pays_actuelle,pays,description)
                if ville_actuelle != ville or pays_actuelle != pays :
                     sg.popup_ok(f"La destination: Ville : {ville_actuelle} | Pays: {pays_actuelle} a bien ete modifier\n"
                           f"par: Nouvelle_ville : {ville} | Nouveau_pays: {pays}")
                     window['ville'].update(ville)
                     window['pays'].update(pays)
                     window['desc'].update(description)
                     window.close()
                     return True
                else :
                    sg.popup("Aucune modification apporter")
                    window.close()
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
            sg.popup("Action annulee !")
    
    except Exception as e :
        sg.popup_error(str(e))
        

def ajouter_dest(role_utilisateur):

    layout = [
        [sg.Text("Les champs marque d'un * sont obligatoire !",text_color='blue')],
        [sg.HorizontalSeparator(pad=(0,15))],

        [sg.Text("Ville*"),sg.Input(key='ville')],
        [sg.Text("Pays*"),sg.Input(key='pays')],

        [sg.HorizontalSeparator(pad=(0,15))],
        [sg.Frame("Detail supplementaire",layout=[[sg.Text("Description"),sg.Multiline(key='desc')]],title_color='blue')],

        [sg.HorizontalSeparator(pad=(0,15))],
        [sg.Button("Ajouter",button_color='blue',key='add'),sg.Button("Retour",button_color='green',key='annuler')]
    ]

    window = sg.Window("Ajouter_Destination",layout)

    while True:
        event,values = window.read()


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

            except Exception as e:
                sg.popup_error(str(e))
        
        if event == sg.WIN_CLOSED or event == 'annuler':
            break
    
    window.close()


dest_vue()
import FreeSimpleGUI as sg
import os ,sys

sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__),'..')))
from Controleur import offre_controleur,reservation_controleur,transport_controleur,destination_controleur


def charger_valeurs_bd(role):

    dest = destination_controleur.afficher_dest()
    villes = []
    for destination in dest:
         villes.append(destination['ville'])

    transports = transport_controleur.afficher_transp(role)
    matricules = []
    for trans in transports:
         matricules.append(trans["matricule"])
    
    return villes,matricules


def vue_detail_offre(param,role,infos_utilisateur): #fenetre modale qui ; au clique sur "VOIR DETAIL" affiche les detail de l'offre correspondante !
    layout = [
        
        [sg.Input(param['nom'],text_color='blue' ,readonly=True, size=(25,1),key='nom',font=("Helvetica", 18, "bold"), justification='center', expand_x=True, pad=(0,10))],
        [sg.HorizontalSeparator()],
        
        [sg.Text("DESTINATION", font=("Helvetica", 10, "bold"), text_color='blue', pad=(0,8))],
        [sg.Text("Ville :", size=(15,1), font=("Helvetica",11,"bold")), sg.Input(param['ville'], readonly=True, size=(25,1))],
        [sg.Text("Pays :", size=(15,1), font=("Helvetica",11,"bold")), sg.Input(param['pays'], readonly=True, size=(25,1))],
        [sg.HorizontalSeparator()],

        [sg.Text("VOYAGE", font=("Helvetica", 10, "bold"), text_color='blue', pad=(0,8))],
        [sg.Text("Prix :", size=(15,1), font=("Helvetica",11,"bold")), sg.Input(f"{param['prix_offre']} € ", readonly=True, size=(25,1))],
        [sg.Text("Départ :", size=(15,1), font=("Helvetica",11,"bold")), sg.Input(param['depart'], readonly=True, size=(25,1))],
        [sg.Text("Retour :", size=(15,1), font=("Helvetica",11,"bold")), sg.Input(param['retour'], readonly=True, size=(25,1))],
        [sg.HorizontalSeparator()],

        [sg.Text("TRANSPORT", font=("Helvetica", 10, "bold"), text_color='blue', pad=(0,8))],
        [sg.Text("Type :", size=(15,1), font=("Helvetica",11,"bold")), sg.Input(param['type_transport'], readonly=True, size=(25,1))],
        [sg.Text("Prix :", size=(15,1), font=("Helvetica",11,"bold")), sg.Input(param['prix_transport'], readonly=True, size=(25,1))],
        [sg.HorizontalSeparator()],
    ]

    if role == 'personnel' :
            layout.append([sg.Button("Retour",key='quitter',size=(15,1), pad=(30,12)),sg.Button("Modifier",key='update',button_color='blue',size=(15,1), pad=(30,12)),
                           sg.Button("Supprimer",key='del',button_color='red',size=(15,1), pad=(30,12))])
    else :
            layout.append([sg.Button("Retour",key='quitter',size=(15,1), pad=(30,12)),sg.Button("Reserver",key='resev',button_color='green',size=(15,1), pad=(30,12))])

    window = sg.Window("Details",layout,element_justification='center', margins=(30,30))

    while True:
        event,values = window.read()
    
        if event in (sg.WIN_CLOSED,'quitter'):
            window.close()
            break

        if event == 'update' and role == 'personnel':
             nom_actuelle = values['nom']
             window.hide()
             if modifier_offre(nom_actuelle,param,role) :
                  return True
             window.un_hide()
        
        if event == 'del':
             nom_actuelle = values['nom']
             choix = sg.popup_ok_cancel(f"Souhaitez-vous supprimer cette offre ?",f"\n Attention cette action est irreversible !")

             if choix == "OK":
                  if supprimer_offre(nom_actuelle,role) :
                       window.close()
                       return True
             else :
                  continue
        
        if event == 'resev':
             nom_actuelle = values['nom']
             mail_client = infos_utilisateur['mail']
             try:
                reservation_controleur.nouvelle_reserv(role,nom_actuelle,mail_client)
                sg.popup("Reservation effectue avec succes !")
                window['resev'].update(disabled=True)
                window.close()
             except Exception as e :
                  sg.popup_error(str(e))
                  break
       
    
    window.close()


def modifier_offre(nom_Actu,param,role):
    villes,matricules = charger_valeurs_bd(role)
    layout = [
        [sg.Text("Nom de l'offre:",size=(18,1), font=("Helvetica",11,"bold"), pad=(0,10)),sg.Input(f"{param['nom']}",key='nom',size=(25,1))],
        [sg.Text("Prix du voyage :",size=(18,1), font=("Helvetica",11,"bold"), pad=(0,10)),
        sg.Input(f"{param['prix_offre']}",key='prix_offre',size=(25,1))],
        [sg.Text("Ville : ",size=(18,1), font=("Helvetica",11,"bold"), pad=(0,10)),
         sg.Combo(values=villes,readonly=True,default_value=param['ville'],key='ville',size=(25,1))],
        [sg.Text("Matricule_Transport : ",size=(18,1), font=("Helvetica",11,"bold"), pad=(0,10)),
        sg.Combo(values=matricules,readonly=True,default_value=param['matricule'],key='mat',size=(25,1))],
        [sg.CalendarButton(button_text="Depart",format="%Y-%m-%d",close_when_date_chosen=True,key='d',
                           size=(18,1),pad=(0,10)),sg.Input(f"{param['depart']}",key='depart')],
        [sg.CalendarButton(button_text="Retour",format="%Y-%m-%d",close_when_date_chosen=True,
                           key='r',size=(18,1),pad=(0,10)),sg.Input(f"{param['retour']}",key='retour')],
        [sg.Button("Valider",key='update',button_color='blue',size=(15,1), pad=(30,12)),
        sg.Button("Annuler",key='quitter',button_color='red',size=(15,1), pad=(30,12))]
         
    ]
    
    window = sg.Window("Modifier_Offre",layout,element_justification='center', margins=(30,30))

    dict_ancienne_valeurs = {
            
        "offre": str(param['nom']),
        "prix_offre": float(param['prix_offre']),
        "depart": param['depart'],
        "retour": param['retour'],
        "ville": str(param['ville']),
        "matricule": str(param['matricule'])
        
            }

    while True :
         event,values = window.read()
        
         if event == sg.WIN_CLOSED or event == 'quitter':
              break
         if event == 'update':
            try:
                nouveau_prix = float(values['prix_offre'].strip().replace(',', '.'))    
                dict_ = {
                    "offre": values['nom'].strip(),
                    "prix_offre": nouveau_prix ,
                    "depart": values['depart'],
                    "retour": values['retour'],
                    "ville": values['ville'],
                    "matricule": values['mat']
                }

                if dict_ == dict_ancienne_valeurs:
                    sg.popup("Aucune modification apportée !")
                    continue # ignore la suite et on retourne au debut de la boucle !

                offre_controleur.mettre_offre_a_jour(nom_Actu,dict_['offre'],dict_["prix_offre"],dict_["depart"],
                                                         dict_["retour"],dict_["ville"],dict_["matricule"],role)
                sg.popup("modification effectue avec succes")
                window.close()
                return True
           
            except Exception as e :
                 sg.popup_error(str(e))

    window.close()


def supprimer_offre(nom,role):
     try:
          offre_controleur.supprimer_offre(nom,role)
          sg.popup(f"suppression de:  {nom} reussie")
          return True
     except Exception as e :
            sg.popup_error(str(e))

def ajouter_offre(role_utilisateur):

    villes,matricules = charger_valeurs_bd(role_utilisateur)

    layout = [
        [sg.Text("Ajouter une Offre", font=("Helvetica", 16, "bold"), justification='center', expand_x=True, pad=(0,6))],
        [sg.HorizontalSeparator()], 
        [sg.Text("Nom de l'offre :",size=(18,1), font=("Helvetica",11,"bold"), pad=(0,10)),sg.Input(key='nom',size=(25,1))],
        [sg.Text("Prix du voyage :",size=(18,1), font=("Helvetica",11,"bold"), pad=(0,10)),sg.Input(key='prix_offre',size=(25,1))],
        [sg.Text("Ville :",size=(18,1), font=("Helvetica",11,"bold"), pad=(0,10)),sg.Combo(values=villes,readonly=True,key='ville',size=(25,1))],
        [sg.Text("Matricule_Transport :",size=(18,1), font=("Helvetica",11,"bold"), pad=(0,10)),sg.Combo(values=matricules,readonly=True,key='mat',size=(25,1))],
        [sg.CalendarButton(button_text="Depart",format="%Y-%m-%d",close_when_date_chosen=True,key='d',
                           size=(18,1),pad=(0,10)),sg.Input(readonly=True,key='depart',size=(20,1))],
        [sg.CalendarButton(button_text="Retour",format="%Y-%m-%d",close_when_date_chosen=True,key='r',
                           size=(18,1),pad=(0,10)),sg.Input(readonly=True,key='retour',size=(20,1))],
        [sg.Button("Ajouter",key='add',size=(15,1), button_color='white on teal', pad=(30,12)),
        sg.Button("Annuler",key='quitter',button_color='red', size=(15,1), pad=(30,12))]
         
    ]

    window = sg.Window("Ajouter_Offre",layout, element_justification='center', margins=(30,30))

    while True :
         event,values = window.read()    

         if event == sg.WIN_CLOSED or event == 'quitter':
              window.close()
              break
         if event == 'add':
            noms = values['nom']
            prix_offre = values['prix_offre'].strip().replace(',','.')
            depart = values['depart']
            retour = values['retour']
            ville = values['ville']
            matricule = values["mat"]

            try:
                 offre_controleur.creer_offre(noms,prix_offre,depart,retour,ville,matricule,role_utilisateur)
                 sg.popup(f"l'offre : {noms} |prix : {prix_offre}€| Depart : {depart},\n a bien ete ajouter !")
                 window['nom'].update('')
                 window['depart'].update('')
                 window['prix_offre'].update('')
                 window[ 'retour'].update('')
                 window['mat'].update('')
                 window['ville'].update('')

                 window.close()
                 return True

            except Exception as e :
                 sg.popup_error(str(e))
                 
    window.close() 

def offres_vue(role_utilisateur,infos_utilisateur):
    
        offres = offre_controleur.afficher_offre() # est un tuple avec tous les details d'une offre
        offres_voyage=[]

        if role_utilisateur == "personnel":
            offres_voyage.append([sg.Button("Ajouter une offre",key='add',size=(15,1), button_color='white on teal', pad=(35,20))])

        if not offres:
            return[[sg.Text("Aucune offre disponible pour le moment.")]]

        for offre in offres: #on boucle les offres stocke en bd pour les afficher de facon dynamique !
            frame = [
                [sg.Text(f"Destination: {offre['ville']}",size=(18,1), font=("Helvetica",11,"bold"), pad=(0,10)),
                sg.Text(f"prix : {offre['prix_offre']} €",size=(18,1), font=("Helvetica",11,"bold"), pad=(0,10)),
                sg.Text(f"Depart : {offre['depart']}",size=(18,1), font=("Helvetica",11,"bold"), pad=(0,10))],
            ]
            
            if role_utilisateur in ('client','personnel'):
                frame.append([sg.Button("Voir details",key= offre["id"],size=(15,1), button_color='blue', pad=(30,12))])
            offres_voyage.append([sg.Frame(f"{offre['nom']}",frame)])

        layout = offres_voyage



        return layout

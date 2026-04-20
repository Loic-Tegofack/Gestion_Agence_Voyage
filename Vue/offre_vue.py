import FreeSimpleGUI as sg
import os ,sys

sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__),'..')))
from Controleur import offre_controleur,reservation_controleur


def vue_detail_offre(param,role,infos_utilisateur): #fenetre modale qui ; au clique sur "VOIR DETAIL" affiche les detail de l'offre correspondante !
    layout = [
        [sg.Text("Nom de l'offre:"),sg.Input(f"{param['nom']}",key='nom',readonly=True),sg.Text("Prix du voyage :"),sg.Input(f" {param['prix_offre']}",readonly=True)],
        [sg.Text("Depart :"),sg.Input(f"{param['depart']}",readonly=True),sg.Text("Retour : "),sg.Input(f"{param['retour']}",readonly=True)],
        [sg.Text("Ville : "),sg.Input(f"{param['ville']}",readonly=True),sg.Text("Pays :"),sg.Input(f"{param['pays']}",readonly=True)],
        [sg.Text("Type Transport : "),sg.Input(f"{param['type_transport']}",readonly=True),sg.Text("Prix Transport : "),sg.Input(f"{param['prix_transport']}")],
         
    ]

    if role == 'personnel' :
            layout.append([sg.Button("Retour",key='quitter'),sg.Button("Modifier",key='update',button_color='blue'),sg.Button("Supprimer",key='del',button_color='red')])
    else :
            layout.append([sg.Button("Retour",key='quitter'),sg.Button("Reserver",key='resev',button_color='green')])

    window = sg.Window("Details",layout)

    while True:
        event,values = window.read()
        nom_actuelle = values['nom']

        if event == 'update' and role == 'personnel':
             window.hide()
             if modifier_offre(nom_actuelle,param,role) :
                  return True
             window.un_hide()
        
        if event == 'del':
             choix = sg.popup_ok_cancel(f"Souhaitez-vous supprimer cette offre ?",f"\n" "Cette attention cette action est irreversible !")

             if choix == "OK":
                  if supprimer_offre(nom_actuelle,role) :
                       window.close()
                       return True
             else :
                  continue
        
        if event == 'resev':
             mail_client = infos_utilisateur['mail']
             try:
                reservation_controleur.nouvelle_reserv(role,nom_actuelle,mail_client)
                sg.popup("Reservation effectue avec succes !")
                window['resev'].update(disabled=True)
             except Exception as e :
                  sg.popup_error(str(e))
                  break
             
        if event == sg.WIN_CLOSED or event == 'quitter':
            break

    
    window.close()


def modifier_offre(nom_Actu,param,role):
    layout = [
        [sg.Text("Nom de l'offre:"),sg.Input(f"{param['nom']}",key='nom')],
        [sg.Text("Prix du voyage :"),sg.Input(f" {param['prix_offre']} ",key='prix_offre')],
        [sg.Text("Depart :"),sg.Input(f"{param['depart']}",key='depart'),sg.Text("Retour : "),sg.Input(f"{param['retour']}",key='retour')],
        [sg.Text("Ville : "),sg.Input(f"{param['ville']}",key='ville')],
        [sg.Text("Matricule_Transport : "),sg.Input(f"{param['matricule']}",key='mat')],
        [sg.Button("Valider",key='update',button_color='blue'),sg.Button("Annuler",key='quitter',button_color='red')]
         
    ]
    
    window = sg.Window("Modifier_Offre",layout)

    while True :
         event,values = window.read()

         if event == sg.WIN_CLOSED or event == 'quitter':
              break
         if event == 'update':
            nom = values['nom']
            prix_offre = values['prix_offre']
            depart = values['depart']
            retour = values['retour']
            ville = values['ville']
            matricule = values["mat"]

            nom_initiale = param['nom']
            prix_initiale = param['prix_offre']
            depart_initiale = param['depart']
            retour_initiale = param['retour']
            ville_initiale = param['ville']
            mat_initiale = param['matricule']

            try:
                if nom_initiale != nom or prix_offre!= prix_initiale or depart != depart_initiale or retour != retour_initiale or ville != ville_initiale or matricule!=mat_initiale:
                    offre_controleur.mettre_offre_a_jour(nom_Actu,nom,prix_offre,depart,retour,ville,matricule,role)
                    sg.popup("modification effectue avec succes")
                    window.close()
                    return True
                else :
                     sg.popup("Aucune modification apporter !")
            except Exception as e :
                 sg.popup_error(str(e))

    window.close()


def supprimer_offre(nom,role):
     try:
          offre_controleur.supprimer_offre(nom,role)
          sg.popup(f"suppression de {nom} reussie")
          return True
     except Exception as e :
            sg.popup_error(str(e))

def ajouter_offre(role_utilisateur):
    layout = [
         
        [sg.Text("Nom de l'offre :"),sg.Input(key='nom')],
        [sg.Text("Prix du voyage :"),sg.Input(key='prix_offre')],
        [sg.Text("Depart :"),sg.Input(key='depart'),sg.Text("Retour : "),sg.Input(key='retour')],
        [sg.Text("Ville : "),sg.Input(key='ville')],
        [sg.Text("Matricule_Transport : "),sg.Input(key='mat')],
        [sg.Button("Ajouter",key='add',button_color='blue'),sg.Button("Annuler",key='quitter',button_color='red')]
         
    ]
    
    window = sg.Window("Ajouter_Offre",layout)

    while True :
         event,values = window.read()

         if event == sg.WIN_CLOSED or event == 'quitter':
              break
         if event == 'add':
            nom = values['nom']
            prix_offre = values['prix_offre']
            depart = values['depart']
            retour = values['retour']
            ville = values['ville']
            matricule = values["mat"]

            try:
                 offre_controleur.creer_offre(nom,prix_offre,depart,retour,ville,matricule,role_utilisateur)
                 sg.popup(f"l'offre : {nom} |prix : {prix_offre}€| Depart : {depart}, a bien ete ajouter !")
                 window['nom'].update('')
                 window['depart'].update('')
                 window['prix_offre'].update('')
                 window[ 'retour'].update('')
                 window['mat'].update('')
                 window['ville'].update('')
                 return True

            except Exception as e :
                 sg.popup_error(str(e))
                 
    window.close()
  
     

def offres_vue(role_utilisateur,infos_utilisateur):
    
        offres = offre_controleur.afficher_offre() # est un tuple avec tous les details d'une offre
        offres_voyage=[]

        if not offres:
            sg.popup("Aucune offre disponible pour le moment.")
            return

        for offre in offres: #on boucle les offres stocke en bd pour les afficher de facon dynamique !
            frame = [
                [sg.Text(f"Destination: {offre['ville']}"),sg.Text(f"prix : {offre['prix_offre']}"),sg.Text(f"Depart : {offre['depart']}")],
            ]
            
            if role_utilisateur in ('client','personnel'):
                frame.append([sg.Button("Voir details",key= offre["id"])])
            offres_voyage.append([sg.Frame(f"{offre['nom']}",frame)])

        layout = offres_voyage

        if role_utilisateur == "personnel":
            layout.append([sg.Button("Ajouter une offre",key='add',button_color='blue')])

        window = sg.Window("Catalogue",layout)
        

        while True:#fenetre principale affichant l'integralite des offres
            event,values = window.read()
            if event == sg.WIN_CLOSED:
                    break

            if event == 'add':
                if ajouter_offre(role_utilisateur) :
                    window.close()
                    offres_vue(role_utilisateur,infos_utilisateur)
                    break 
                
            if isinstance(event,int):#isinstance verifie au clic si le type de event est int , si c'est le cas il renvoie True , sinon false
                for offre in offres:
                    if event == offre["id"]: #on verifie parmis les offres celles sur laquelle on a cliquer !
                        if vue_detail_offre(offre,role_utilisateur,infos_utilisateur) :#appel la focntion  vue_detail_offre qui est une fenetre modale avec tous les detail de l'offre correspondate
                            window.close()
                            offres_vue(role_utilisateur,infos_utilisateur)
                            break 
                
        window.close()


            




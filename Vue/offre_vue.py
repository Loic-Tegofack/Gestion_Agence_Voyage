import FreeSimpleGUI as sg
import os ,sys

sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__),'..')))
from Controleur import offre_controleur


def vue_detail_offre(param,role): #fenetre modale qui au clique sur "VOIR DETAIL" affiche les detail de l'offre correspondante !
    layout = [
        [sg.Text("Nom de l'offre:"),sg.Input(f"{param['nom']}",key='nom',readonly=True),sg.Text("Prix du voyage :"),sg.Input(f" {param['prix_offre']}",readonly=True)],
        [sg.Text("Depart :"),sg.Input(f"{param['depart']}",readonly=True),sg.Text("Retour : "),sg.Input(f"{param['retour']}",readonly=True)],
        [sg.Text("Ville : "),sg.Input(f"{param['ville']}",readonly=True),sg.Text("Pays :"),sg.Input(f"{param['pays']}",readonly=True)],
        [sg.Text("Type Transport : "),sg.Input(f"{param['type_transport']}",readonly=True),sg.Text("Prix Transport : "),sg.Input(f"{param['prix_transport']}")],
         
    ]

    if role == 'personnel' :
            layout.append([sg.Button("Retour",key='quitter'),sg.Button("Modifier",key='update',button_color='blue'),sg.Button("Supprimer",key='del',button_color='red')])
    else :
            layout.append([sg.Button("Retour",key='quitter')])

    window = sg.Window("Details",layout)

    while True:
        event,values = window.read()
        nom_actuelle = values['nom']

        if event == 'update' and role == 'personnel':
             window.hide()
             modifier_offre(nom_actuelle,param,"personnel")
             window.un_hide()
        
        if event == 'del':
             choix = sg.popup_ok_cancel(f"Souhaitez-vous supprimer cette offre ?",f"\n" "Cette attention cette action est irreversible !")

             if choix == "OK":
                  supprimer_offre(nom_actuelle,"personnel")
                  window.close()
                  return
             else :
                  sg.popup("Action annuler !")
             
            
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

            try:
                offre_controleur.mettre_offre_a_jour(nom_Actu,nom,prix_offre,depart,retour,ville,matricule,role)
                sg.popup("modification effectue avec succes")
                window.close()
            except Exception as e :
                 sg.popup_error(str(e))

    window.close()


def supprimer_offre(nom,role):
     try:
          offre_controleur.supprimer_offre(nom,role)
          sg.popup(f"suppression de {nom} reussie")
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

            except Exception as e :\
            
                 sg.popup_error(str(e))
                 
    window.close()
  
     

def offres(role_utilisateur):
    
    while True:#fenetre principale affichant l'integralite des offres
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
        event,values = window.read()

        if event == sg.WIN_CLOSED:
                break

        if event == 'add':
             window.hide()
             ajouter_offre("personnel")
             window.un_hide()
        
        if isinstance(event,int):#isinstance verifie au clic si le type de event est int , si c'est le cas il renvoie True , sinon false
            window.hide() #on masque la fenetre principale pour afficher les details de l'offre sur laquelle on a cliquer !
            for offre in offres:
                if event == offre["id"]: #on verifie parmis les offres celles sur laquelle on a cliquer !
                    vue_detail_offre(offre,"personnel") #appel la focntion  vue_detail_offre qui est une fenetre modale avec tous les detail de l'offre correspondate
            window.un_hide()


        window.close()

  
            




import FreeSimpleGUI as sg

import sys,os

sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__),'..')))
from Controleur import utilisateur_controleur,offre_controleur,destination_controleur,transport_controleur
from Vue import transport, destination_vue,offre_vue,connexion_vue,reservation_vue

com = connexion_vue.con


def menu_scrollable(layout,taille=(600,500)): #definir une barre de scroll
    if not layout:
        raise ValueError("veuillez renseigner un layout")
    scroll = [[sg.Column(layout,scrollable=True,vertical_scroll_only=True,
                         element_justification='center',size=taille,expand_x=True,
                         expand_y=True)]]
    
    return scroll


def modifier_client_personnel(role, client):
    """client = [nom, prenom, mail, tel]  (une ligne du tableau)"""
    layout = [
        [sg.Text("Nom:",          size=(12,1)), sg.Input(client[0],      key='nom')],
        [sg.Text("Prenom:",       size=(12,1)), sg.Input(client[1],      key='prenom')],
        [sg.Text("E-Mail:",       size=(12,1)), sg.Input(client[2],      key='mail')],
        [sg.Text("Contact:",      size=(12,1)), sg.Input(str(client[3]), key='tel')],
        [sg.Text("Mot de passe:", size=(12,1)), sg.Input(password_char='*', key='mdp')],
        [sg.Button("Modifier", button_color='blue', key='update'),
         sg.Button("Annuler",  button_color='red',  key='out')]
    ]
    window = sg.Window("Modifier Client", layout,
                       element_justification='center', margins=(20, 20))

    while True:
        event, values = window.read()

        if event in (sg.WIN_CLOSED, 'out'):
            window.close()
            return False

        if event == 'update':
            try:
                utilisateur_controleur.modifier_client(
                    role,
                    client[0],       # nom actuel
                    client[1],       # prenom actuel
                    client[2],       # mail actuel (clé de recherche)
                    values['mail'],  # nouveau mail
                    values['tel'],
                    values['mdp']
                )
                sg.popup("Client modifie avec succes !")
                window.close()
                return True
            except Exception as e:
                sg.popup_error(str(e))

        window.close()
        return False


def vue_personnel(infos_personnel):

    if infos_personnel['role'] != 'personnel':
        sg.popup_error("Vous n'avez pas le niveau requis pour executer cette action")
        return

    layout_offres = offre_vue.offres_vue(infos_personnel['role'],infos_personnel)
    layout_destination,lieu = destination_vue.dest_vue(infos_personnel['role'])
    layout_transport = transport.transp_vue(infos_personnel['role'])
    layout_reservation,resev = reservation_vue.afficher_resev(infos_personnel['role'])

    liste_clients = utilisateur_controleur.listes_client(infos_personnel['role'])
    clients = []
    if not liste_clients:
        return [[sg.Text("Aucun clients enregistrer pour le moment !")]]
    
    for client in liste_clients:
        clients.append([client['nom'],client['prenom'],client['mail'],client['tel']])
    
    layout_client = [ 
                     [sg.Table(values=clients,headings=("Nom","Prenom","Mail","Tel"),key='tab_client',
                                enable_events=True,right_click_menu=['&Menu',["Supprimer Client","Modifier Compte"]],
                                justification='center',auto_size_columns=True,expand_x=True,alternating_row_color='green')]

                    ]
    
    onglet = [[sg.Tab("Gestion des Offres",menu_scrollable(layout_offres),key='offres')],
              [sg.Tab("Gestion des destinations",layout_destination,key='dest')],
              [sg.Tab("Gestion des Transport",menu_scrollable(layout_transport),key='transp')],
              [sg.Tab("Gestion des reservations",layout_reservation,key='reserv')],
              [sg.Tab("Gestion des Clients",layout_client,key='customer')]
             ]

    layout = [[sg.Text(f"Connecte : {infos_personnel['nom']} {infos_personnel['prenom']}",
                       text_color='green',font=("Helvetica", 14, "bold"), pad=(0,10), expand_x=True, justification='center')],
              [sg.TabGroup(onglet,title_color='green',expand_x=True,expand_y=True)],
              [sg.Button("Se Deconnecter",key='out',button_color='red')]
             ]
    
    window = sg.Window("Personnel de l'agence",layout,resizable=True)

    ligne_selectionnee = None
    infos_client = None

    while True:
        event,values = window.read()

        if event in ('out',sg.WIN_CLOSED):
            com.deconnexion()
            window.close()
            break
        if event == 'add':
            if offre_vue.ajouter_offre(infos_personnel['role']) :
                window.close()
                vue_personnel(infos_personnel)
                break
 
        if isinstance(event,int):#isinstance verifie au clic si le type de event est int , si c'est le cas il renvoie True , sinon false
            offres = offre_controleur.afficher_offre() # est un tuple avec tous les details d'une offre
            for offre in offres:
                if event == offre["id"]: #on verifie parmis les offres celles sur laquelle on a cliquer !
                    if offre_vue.vue_detail_offre(offre,infos_personnel['role'],infos_personnel) :#appel la focntion  vue_detail_offre qui est une fenetre modale avec tous les detail de l'offre correspondate
                        window.close()
                        vue_personnel(infos_personnel)
                        break

        else:
          if isinstance(event,str):
            if event.startswith('modif'):
                tout_transport = transport_controleur.afficher_transp(infos_personnel['role'])
                event_mat = event.replace('modif_','') #on remplace le caractere "modif" present dans event par une chaine de caractere vide !
                for transps in tout_transport:
                    if event_mat == transps['matricule']:
                        if transport.modifier_transport(infos_personnel['role'],transps):
                            vue_personnel(infos_personnel)
                            break
                    
            else:
              if event.startswith('supp'):
                    event_mat = event.replace('supp_','')
                    if transport.supprimer_transport(infos_personnel['role'],event_mat) :
                        window.close()
                        vue_personnel(infos_personnel)
                        break
                    else:
                        continue
    
        if event == 'tableau':
            ligne_selectionnee = values['tableau'] #liste contenant les indices(ou id) des lignes selectionnee
            if ligne_selectionnee:
                index = ligne_selectionnee[0]#on recupere le premier id de la liste
                destination = lieu[index]
                window.hide()
                if destination_vue.detail_dest(infos_personnel['role'],destination):
                    dest = destination_controleur.afficher_dest()
                    lieu = []
                    for destinations in dest:
                         lieu.append([destinations['ville'],destinations['pays'],destinations['description']])
                    window['tableau'].update(values=lieu)
                
                window.un_hide()
        
        if event == 'add_dest':
            if destination_vue.ajouter_dest(infos_personnel['role']):
                window.close()
                vue_personnel(infos_personnel)
                break
        
        if event =='add_transp':
            if transport.ajouter_transport(infos_personnel['role']):
                window.close()
                vue_personnel(infos_personnel)
                break

#Suppression multiple des reservations via le boutons "Supprimer Reservation"        
        if event == 'delete_resev':

            if not values['tab'] :
                    sg.popup("Aucune Reservation n'a ete supprimer !")
                    continue
            
            count = 0
            reponse = sg.popup_yes_no("Souhaitez-vous supprimer cette (ou ces) reservation(s) ?\nCette action est irreversible")
            if reponse == 'Yes':

                for element in values['tab']:
                    reservations = resev[element]
                    try:
                        if reservation_vue.supprimer_reservation(reservations[9],infos_personnel['role'],reservations[0]):
                            count += 1
                        else:
                            pass

                    except Exception as e:
                        sg.popup(str(e))
                        continue
                sg.popup(f"{count} Reservation(s) on ete supprimer avec succes !")
                
                if count !=0 :
                    window.close()
                    vue_personnel(infos_personnel)
                    break

            else:
                pass
                   
        
        if event == 'tab':
            if values['tab']:
                ligne_selectionnee = values['tab'][0]
            
        if event == "Supprimer":
            reservation =  resev[ligne_selectionnee]
            reponse = sg.popup_yes_no("Souhaitez-vous supprimer cette reservation ?\nCette action est irreversible")
            if reponse == 'Yes':
                if reservation_vue.supprimer_reservation(reservation[9],infos_personnel['role'],reservation[0]):
                    sg.popup("Réservation supprimée")
                    window.close()
                    vue_personnel(infos_personnel)
                    break
            else:
                pass
            
        if event == "Modifier":
            reservation =  resev[ligne_selectionnee]
            if reservation_vue.modifier_resev(infos_personnel['role'],reservation):
                window.close()
                vue_personnel(infos_personnel)
                break
        if event =='Annuler':
            reservation =  resev[ligne_selectionnee]
            if reservation_vue.annuler_reservation(infos_personnel['role'],reservation[9],reservation[0]):
                window.close()
                vue_personnel(infos_personnel)
                break
        
                    
        if event == 'tab_client' :
            if values['tab_client']:
                infos_client=values['tab_client'][0]

        if event == 'Supprimer Client':
            customer = clients[infos_client]
            reponse = sg.popup_yes_no("Souhaitez-vous supprimer ce client ?")
            if reponse == 'Yes':
                try:
                    utilisateur_controleur.supprimer_client(infos_personnel['role'],customer[2])
                    sg.popup(f"Le client d'addresse mail : {customer[2]} a ete supprime avec succes !")
                    window.close()
                    vue_personnel(infos_personnel)
                    break

                except Exception as e:
                    sg.popup_error(str(e))
        
        if event == 'Modifier Compte':
            if infos_client is not None:
                customer = clients[infos_client]
                if modifier_client_personnel(infos_personnel['role'], customer):
                    window.close()
                    vue_personnel(infos_personnel)
                    break
            else:
                sg.popup("Veuillez d'abord selectionner un client dans la liste.")


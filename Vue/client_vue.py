import FreeSimpleGUI as sg
import sys,os

sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__),'..')))
from Controleur import reservation_controleur,offre_controleur,utilisateur_controleur
from Vue import offre_vue,reservation_vue,connexion_vue

com = connexion_vue.con

                    
def menu_scrollable(layout,taille=(600,500)):
    if not layout:
        raise ValueError("veuillez renseigner un layout")
    scroll = [[sg.Column(layout,scrollable=True,vertical_scroll_only=True,
                         element_justification='center',size=taille,expand_x=True,
                         expand_y=True)]]
    
    return scroll

def modifier_mes_infos(infos_client,infos):

    if infos_client['role'] !='client':
         sg.popup("Vous n'avez pas les droits d'acces necessaire pour executer cette action!")
         return
    compte = [ [sg.Text("Nom:"),sg.Input(infos['nom'],key='nom')],
               [sg.Text("Prenom:"),sg.Input(infos['prenom'],key='prenom')],
               [sg.Text("E-Mail:"),sg.Input(infos['mail'],key='mail')],
               [sg.Text("Contact:"),sg.Input(infos['tel'],key='tel')],
               [sg.Text("Mot de Passe:"),sg.Input(password_char='*',key='mdp')],
               [sg.Button("Modifier",button_color='blue',key='update'),sg.Button("Quitter",button_color='red',key='out')]
            ]
    
    window = sg.Window("Mise a jour compte",compte)
    while True:
        event,values = window.read()
   
        if event in (sg.WIN_CLOSED,'out'):
            window.close()
            return None

        if event == 'update':
            rien_changer = (
                values['nom']    == infos['nom']    and
                values['prenom'] == infos['prenom'] and
                values['mail']   == infos['mail']   and
                values['tel']    == str(infos['tel']) and
                not values['mdp']  # champ mdp vide = pas de changement
            )
            if rien_changer:
                sg.popup("Aucune modification effectuee !")
                continue

            try:
                utilisateur_controleur.modifier_client(
                    infos_client['role'],
                    infos_client['nom'],
                    infos_client['prenom'],
                    infos_client['mail'],   # ancien mail (clé de recherche)
                    values['mail'],         # nouveau mail
                    values['tel'],
                    values['mdp']
                )

                sg.popup("Informations modifiees avec succes !")
                window.close()
                # on retourne les nouvelles valeurs pour que l'appelant
                # puisse rafraichir l'interface avec les bonnes données
                return {
                    "nom":    values['nom'],
                    "prenom": values['prenom'],
                    "mail":   values['mail'],
                    "tel":    values['tel'],
                    "mdp":    values['mdp'],
                    "role":   infos_client['role']
                }
            except Exception as e:
                sg.popup_error(str(e))
                continue

def interface_client(infos_client):

    if  infos_client is None:
       layout_invite = offre_vue.offres_vue(None,infos_client)

       invite = [ [sg.Tab("Catalogue des Offres",menu_scrollable(layout_invite),key='offres')]]

       fenetre = [ 
               [sg.Button("Se Connecter/Creer un compte",key='invite',button_color='green')],
               [sg.TabGroup(invite,expand_x=True, expand_y=True)],
               [sg.Button("Quitter",button_color='white on red',key='quitter',size=(18,1), pad=(20,10))]
            ]
       root = sg.Window("Espace Invite",fenetre,resizable=True,element_justification='center', margins=(20,20))

       while True:
           event,values = root.read()

           if event in (sg.WIN_CLOSED ,'quitter' ):
                root.close()
                return False
           if event == 'invite':
               root.close()
               return True
           
 
    
    if infos_client['role'] == 'personnel':
         sg.popup("Vous n'avez pas les droits d'acces necessaire pour acceder a cette interface!")
         return

    infos_personnelle = utilisateur_controleur.rechercher_un_client(infos_client['mail'],infos_client['role'])
    if not infos_personnelle:
        return
    
    layout_compte = [ [sg.Text("Nom:"),sg.Input( infos_personnelle['nom'],readonly=True,key='nom')],
                      [sg.Text("Prenom:"),sg.Input( infos_personnelle['prenom'],readonly=True,key='prenom')],
                      [sg.Text("E-Mail:"),sg.Input( infos_personnelle['mail'],readonly=True,key='mail')],
                      [sg.Text("Contact:"),sg.Input( infos_personnelle['tel'],readonly=True,key='tel')],
                      [sg.Button("Modifier Mes informations",button_color='blue',key='modif')]
                     ]


      
    layout_reservations = reservation_vue.mes_reservations(infos_client['role'],infos_client['mail'])
    layout_offres = offre_vue.offres_vue(infos_client['role'],infos_client)
    layout_historique = reservation_vue.historique(infos_client['mail'],infos_client['role'])
                    

    onglet = [ [sg.Tab("Catalogue des Offres",menu_scrollable(layout_offres),key='offres')],
               [sg.Tab("Mes Reservations",menu_scrollable(layout_reservations),key='reservation')],
               [sg.Tab("Mon Historique", menu_scrollable(layout_historique),key='historique')],
               [sg.Tab("Mon Compte",layout_compte,key='compte')]
             ]

    layout = [ 
               [sg.Text(f"Bonjour {infos_client['nom']} {infos_client['prenom']} !",font=("Helvetica", 14, "bold"),
                         pad=(0,10), expand_x=True, justification='center')],
               [sg.TabGroup(onglet,expand_x=True, expand_y=True)],
               [sg.Button("Quitter",button_color='white on red',key='quitter',size=(18,1), pad=(20,10))]
            ]

    window = sg.Window("Mon espace Voyage",layout,resizable=True,element_justification='center', margins=(20,20))
    while True:
        event ,values = window.read()

        if event in (sg.WIN_CLOSED ,'quitter' ):
            com.deconnexion()
            window.close()
            break

        if isinstance(event,int):#isinstance verifie au clic si le type de event est int , si c'est le cas il renvoie True , sinon false
            offres = offre_controleur.afficher_offre()
            for offre in offres:
               if event == offre["id"]: #on verifie parmis les offres celles sur laquelle on a cliquer !
                    window.hide()
                    if offre_vue.vue_detail_offre(offre,infos_client['role'],infos_client) :#appel la focntion  vue_detail_offre qui est une fenetre modale avec tous les detail de l'offre correspondate
                         window.close()
                    interface_client(infos_client)
                    break
                
                        
        else:
            if event.startswith('disc'):
                event_reservation = event.replace('disc_','')
                reservations = reservation_controleur.reservations_client(infos_client['mail'])
                for resev in reservations:
                    if event_reservation == str(resev['id']):
                        if reservation_vue.annuler_reservation(infos_client['role'],resev['mail'],resev['offre']) :
                            window[f'Reservation_{event_reservation}'].update(visible = False)
        
        if event == 'modif':
            compte = utilisateur_controleur.rechercher_un_client(
                infos_client['mail'], infos_client['role']
            )
            nouvelles_infos = modifier_mes_infos(infos_client, compte)
            if nouvelles_infos:
                # on met à jour le dict local puis on recharge l'interface
                infos_client.update(nouvelles_infos)
                window.close()
                interface_client(infos_client)
                break
                


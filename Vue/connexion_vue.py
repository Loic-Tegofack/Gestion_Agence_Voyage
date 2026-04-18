import FreeSimpleGUI  as sg
import os ,sys

sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__),'..')))
from Controleur import Session , utilisateur_controleur
con = Session.Connection("agence")

def connexion():

    layout = [
    [sg.Text("Bienvenue sur notre appli de Voyage , veuillez saisir vous identifiant pour vous connecter !")],
    [sg.Text("mail"),sg.InputText(key='mail')],
    [sg.Text("Mot de passe"),sg.InputText(key='mdp',password_char='*')],
    [sg.Button("Connexion",key='connect'),sg.Button("Creer Un compte",key='creer')]

    ]
    window = sg.Window("Authentification",layout)

    while True :
        event,values = window.read()

        if event == sg.WIN_CLOSED :
            break
        if event == 'connect':
            try:
                user = con.connexion(values['mail'],values['mdp'])

                if not user :
                    sg.popup("Vous n'avez pas de compte , veuillez en creer un  merci ! ")
                else :
                    window.hide()
                    role = user["role"]
                    sg.popup("Bienvenue|Welcome !!")
                    window['mail'].update('')
                    window['mdp'].update('')
            
                    window.close()
                    import offre_vue
                    offre_vue.offres("personnel")

            except Exception as e :
                    sg.popup_error(str(e))
            
        if event == 'creer':
            window.close()
            creer_un_compte()

    window.close()


def creer_un_compte(): 
    
    frame= [
                [sg.Text("Nom* :"),sg.Input(key='nom')],
                [sg.Text("prenom* :"),sg.Input(key='prenom')],
                [sg.Text("Email* :"),sg.Input(key='mail')],
                [sg.Text("Contact* :"),sg.Input(key='tel')],
                [sg.Text("Mot de Passe* :"),sg.Input(key='mdp',password_char='*')],
            ]

    layout = [
        [sg.Text("Bienvenue sur notre appli de voyage , merci de creer votre compte pour profiter de toute les fonctionnalitees !")],
        [sg.Frame("Inscription",frame)],
        [sg.Button("S'inscrire",key='auth'),sg.Button("Se Connecter",key='con')]
    ]

    window = sg.Window("Creer Mon compte",layout)

    while True:

        event,values = window.read()
        if event == sg.WIN_CLOSED:
            break
        if event == 'con':
            window.close()
            connexion()
        
        if event == 'auth':
            if len(values['mdp']) and len(values['mdp'])<  6 :
                sg.popup("Votre mot de passe doit contenir au moins 06 caracterer !")
            elif len(values['tel']) < 10:
                sg.popup("votre numero de telephone ne contient pas assez de chiffre")
            elif  len (values['tel']) >10 :
                sg.popup("votre numero de telephone contient trop de chiffre")

            elif not "@" in values['mail'] or "." not in values['mail'] : 
                sg.popup_error("Votre adresse email n'est pas valide , veuillez reessayer!")
            else :
                try:
                    utilisateur_controleur.ajout_client(values['nom'],values['prenom'],values['mail'],values['tel'],values['mdp'])
                    sg.popup(f"Bienvenue {values['nom']} votre compte a ete creer avec succes !")
                    window['nom'].update('')
                    window['prenom'].update('')
                    window['mail'].update('')
                    window['tel'].update('')
                    window['mdp'].update('')

                    window.close()
                    import offre_vue
                    offre_vue.offres("client")

                    

                except Exception as e :
                    sg.popup_error(str(e))

    window.close()

connexion()



            
            

    